# -*- coding: utf-8 -*-
"""
把 .xlsx/.xlsm 拆成「文字转储 + 内嵌图片」，供 Claude 阅读图文需求文档。

用法:
    python extract_xlsx.py <输入.xlsx> [输出目录]

输出(默认 %TEMP%/xlsx_doc/<文件名>/):
    summary.md              总览: sheet 列表、图片清单、警告
    sheet_<i>_<名称>.txt    每个 sheet 的非空单元格, 格式: 坐标 [合并范围]: 内容
    sheet_<i>_<名称>.tsv    同一 sheet 的完整网格(TSV): 第 n 行=Excel 第 n 行, 列亦对齐
    images/<图片>           内嵌图片, 文件名含 sheet 名和锚点位置(如 需求说明_B12_img1.png)

依赖: openpyxl (读单元格); 图片提取用标准库 zipfile+ElementTree, 不依赖 Pillow。
"""
import datetime as _dt
import math
import os
import posixpath
import re
import shutil
import sys
import tempfile
import zipfile
import xml.etree.ElementTree as ET

try:
    from openpyxl import load_workbook
    from openpyxl.utils import get_column_letter
except ImportError:
    print('缺少 openpyxl, 请先安装: pip install openpyxl')
    sys.exit(5)

if hasattr(sys.stdout, 'reconfigure'):   # Windows GBK 控制台防乱码
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

MAX_CELL_CHARS = 1500   # 单元格文本截断阈值
MAX_ROWS = 20000        # 行数截断阈值
MAX_COLS = 500          # 列数截断阈值

MAIN_NS = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
RID_NS = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
REL_NS = '{http://schemas.openxmlformats.org/package/2006/relationships}'
XDR_NS = '{http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing}'
A_NS = '{http://schemas.openxmlformats.org/drawingml/2006/main}'


def safe_name(s):
    """文件名安全化: 去掉 Windows 非法字符和空白, 限长, 不留首尾下划线。"""
    return re.sub(r'[\\/:*?"<>|\s]+', '_', str(s))[:50].strip('_')


def format_value(v):
    """单元格值 → 显示文本。
    - datetime/date 去掉无意义的 00:00:00
    - 裸整数落在 Excel 日期序列号区间(1954~2119 年)时附注换算结果
    - 尾部空白清理
    """
    if v is None:
        return ''
    if isinstance(v, _dt.datetime):
        return v.strftime('%Y-%m-%d %H:%M:%S') if (v.hour or v.minute or v.second) else v.strftime('%Y-%m-%d')
    if isinstance(v, _dt.date):
        return v.strftime('%Y-%m-%d')
    if isinstance(v, _dt.time):
        return v.strftime('%H:%M:%S')
    s = str(v).rstrip()
    if isinstance(v, int) and not isinstance(v, bool) and 20000 <= v <= 80000:
        d = _dt.datetime(1899, 12, 30) + _dt.timedelta(days=v)   # Excel 序列号标准换算
        return '%d (疑似Excel日期: %s)' % (v, d.strftime('%Y-%m-%d'))
    return s


def dump_sheets(src, outdir, warnings):
    """用 openpyxl 读两遍: data_only=True 拿计算值, 普通模式拿公式。"""
    wb_v = load_workbook(src, data_only=True)
    wb_f = load_workbook(src, data_only=False)

    sheet_infos = []
    for idx, name in enumerate(wb_v.sheetnames, 1):
        ws = wb_v[name]
        wsf = wb_f[name]
        max_r = min(ws.max_row or 0, MAX_ROWS)
        max_c = min(ws.max_column or 0, MAX_COLS)
        if (ws.max_row or 0) > MAX_ROWS or (ws.max_column or 0) > MAX_COLS:
            warnings.append('sheet[%s] 超出截断上限, 只导出前 %d 行 x %d 列' % (name, MAX_ROWS, MAX_COLS))

        merged = list(ws.merged_cells.ranges)
        top_left = {}   # 合并区左上角坐标 -> 范围字符串
        for rng in merged:
            top_left[rng.coord.split(':')[0]] = str(rng)

        fname = 'sheet_%d_%s.txt' % (idx, safe_name(name))
        tfname = 'sheet_%d_%s.tsv' % (idx, safe_name(name))
        n_cells = n_comments = n_truncated = n_nocache = 0
        with open(os.path.join(outdir, fname), 'w', encoding='utf-8') as f, \
             open(os.path.join(outdir, tfname), 'w', encoding='utf-8') as tf:
            f.write('# sheet: %s | 可见性: %s | 使用范围: %s | 合并区: %d 个 | 网格版: %s\n' % (
                name, ws.sheet_state, ws.dimensions, len(merged), tfname))
            if merged:
                shown = [str(r) for r in merged[:200]]
                f.write('合并区列表: %s%s\n' % (', '.join(shown), '' if len(merged) <= 200 else ' …(仅列前200)'))
            f.write('-' * 60 + '\n')
            tsv_buf = []   # 行字符串缓冲, 全部行写完再裁尾部全空行(中间空行保留以对齐行号)
            for row, frow in zip(ws.iter_rows(min_row=1, max_row=max_r, max_col=max_c),
                                 wsf.iter_rows(min_row=1, max_row=max_r, max_col=max_c)):
                tsv_vals = []
                fmap = {c.column: c.value for c in frow
                        if isinstance(c.value, str) and c.value.startswith('=')}
                for c in row:
                    v = c.value
                    formula = fmap.get(c.column)
                    s = format_value(v)
                    # 网格版: 全量进 TSV, 换行/制表压成单行占位符
                    t = s.replace('\t', ' ').replace('\r', '⏎').replace('\n', '⏎')
                    if not s and formula:
                        # 无缓存计算值(文件未经 Excel 打开保存过) → 回填公式原文, 避免 TSV 一片空白
                        t = formula.replace('\t', ' ').replace('\r', '⏎').replace('\n', '⏎')
                        n_nocache += 1
                    tsv_vals.append(t)
                    if not s and formula is None:
                        continue    # 空值/纯空格串不进坐标版, 减噪音
                    if len(s) > MAX_CELL_CHARS:
                        s = s[:MAX_CELL_CHARS] + '…[截断, 原%d字符]' % len(s)
                        n_truncated += 1
                    tag = ' [合并%s]' % top_left[c.coordinate] if c.coordinate in top_left else ''
                    # 多行文本整体缩进, 保持一行一坐标的排版
                    body = s.replace('\r\n', '\n').replace('\n', '\n    ↳ ')
                    f.write('%s%s: %s\n' % (c.coordinate, tag, body))
                    if formula and v is None:
                        f.write('%s公式: %s\n' % (c.coordinate, formula))
                    if c.comment is not None and c.comment.text:
                        ct = c.comment.text
                        if len(ct) > MAX_CELL_CHARS:
                            ct = ct[:MAX_CELL_CHARS] + '…[批注截断, 原%d字符]' % len(ct)
                        f.write('%s批注: %s\n' % (c.coordinate, ct.replace('\n', ' ')))
                        n_comments += 1
                    n_cells += 1
                tsv_buf.append('\t'.join(tsv_vals))
            while tsv_buf and not tsv_buf[-1].strip():
                tsv_buf.pop()
            tf.write('\n'.join(tsv_buf) + ('\n' if tsv_buf else ''))
        if n_truncated:
            warnings.append('sheet[%s] 有 %d 个单元格文本超 %d 字符被截断' % (name, n_truncated, MAX_CELL_CHARS))
        if n_nocache:
            warnings.append('sheet[%s] 有 %d 个公式格无缓存计算值(文件可能未经 Excel 打开保存), TSV 已回填公式原文' % (name, n_nocache))
        sheet_infos.append((idx, name, fname, tfname, n_cells, n_comments))
    return sheet_infos


def norm_zip_path(base_dir, target):
    """把 rels 里的相对 Target 换算成 zip 内绝对路径。base_dir 是 Target 所在 rels 文件的目录。"""
    t = target.lstrip('/')
    if t.startswith('xl/'):
        return posixpath.normpath(t)
    return posixpath.normpath(posixpath.join(base_dir, t))


def extract_images(zf, outdir, warnings):
    """解析 drawing XML, 把图片按 锚点位置 命名导出。返回 [(sheet名, 位置, 文件名, 包内路径)]"""
    names = zf.namelist()
    images = []
    # 排除目录条目(zip 里的 'xl/media/' 本身)
    unparsed = [n for n in names if n.startswith('xl/media/') and not n.endswith('/')]

    try:
        wb_xml = ET.fromstring(zf.read('xl/workbook.xml'))
        wb_rels = ET.fromstring(zf.read('xl/_rels/workbook.xml.rels'))
        rid_to_target = {r.get('Id'): r.get('Target') for r in wb_rels}
        sheet_rids = [(s.get('name'), s.get(RID_NS + 'id')) for s in wb_xml.iter(MAIN_NS + 'sheet')]

        for sheet_name, rid in sheet_rids:
            k = 0    # 该 sheet 图片序号, 放 drawing 循环外: 一 sheet 多 drawing 时不重置, 防同名覆盖
            target = rid_to_target.get(rid) or ''
            sheet_path = norm_zip_path('xl', target)
            rels_path = sheet_path.replace('worksheets/', 'worksheets/_rels/') + '.rels'
            if rels_path not in names:
                continue
            s_rels = ET.fromstring(zf.read(rels_path))
            for rel in s_rels:
                if not (rel.get('Type') or '').endswith('/drawing'):
                    continue
                # sheet 的 rels 在 xl/worksheets/_rels/ 下, 相对路径基准是 xl/worksheets/
                dpath = norm_zip_path('xl/worksheets', rel.get('Target'))
                # 图片关系: drawing 的 rels 里 rId -> xl/media/xxx
                rid2media = {}
                drels_path = 'xl/drawings/_rels/' + os.path.basename(dpath) + '.rels'
                if drels_path in names:
                    for r2 in ET.fromstring(zf.read(drels_path)):
                        t = r2.get('Target') or ''
                        if '/media/' in t:
                            rid2media[r2.get('Id')] = norm_zip_path('xl/drawings', t)
                dxml = ET.fromstring(zf.read(dpath))
                for anchor in dxml:
                    col = row = None
                    frm = anchor.find(XDR_NS + 'from')
                    if frm is not None:
                        cc, rr = frm.find(XDR_NS + 'col'), frm.find(XDR_NS + 'row')
                        if cc is not None and rr is not None:
                            col, row = int(cc.text), int(rr.text)
                    for blip in anchor.iter(A_NS + 'blip'):
                        mpath = rid2media.get(blip.get(RID_NS + 'embed'))
                        if not mpath or mpath not in names:
                            continue
                        k += 1
                        if col is not None and row is not None:
                            pos = '%s%d' % (get_column_letter(col + 1), row + 1)   # 锚点转 0基->1基
                        else:
                            pos = 'pos未知'
                        ext = os.path.splitext(mpath)[1] or '.png'
                        out = '%s_%s_img%d%s' % (safe_name(sheet_name), pos, k, ext)
                        with open(os.path.join(outdir, 'images', out), 'wb') as fo:
                            fo.write(zf.read(mpath))
                        images.append((sheet_name, pos, out, mpath))
                        if mpath in unparsed:
                            unparsed.remove(mpath)
    except Exception as e:
        warnings.append('图片锚点解析失败(%s), 降级为按包内序号导出' % e)

    if unparsed:  # 兜底: 没被锚点关联的图片按原名导出
        for mpath in unparsed:
            out = '无锚点_' + os.path.basename(mpath)
            with open(os.path.join(outdir, 'images', out), 'wb') as fo:
                fo.write(zf.read(mpath))
            images.append(('?', '?', out, mpath))
        warnings.append('有 %d 张图片未解析出所属 sheet/位置, 用"无锚点_"前缀导出' % len(unparsed))
    return images


def make_view_copies(imgdir, warnings):
    """大图处理(装有 Pillow 时), 原图保留:
    1. *_view.jpg  整体缩图(最长边1568): 看布局, 小字已不可靠
    2. *_tileN.jpg 高清条带(宽≤2000, 条带核心高≤1200, 前后各外扩160px): 逐字转录文案用
    触发条件(按像素, 与文件体积无关): 最长边>1568 或 高>1200 (体积小但分辨率高的图也要切)。
    小图(两个条件都不满足)原样直传, 保真最好, 不生成任何衍生文件。
    高≤1200 的宽扁图只生成 _view、无 tile(SKILL.md 限制区有说明)。
    """
    try:
        from PIL import Image
        Image.MAX_IMAGE_PIXELS = None
    except ImportError:
        return
    for fn in os.listdir(imgdir):
        p = os.path.join(imgdir, fn)
        if not os.path.isfile(p):
            continue
        try:
            stem = os.path.splitext(fn)[0]
            with Image.open(p) as im:
                im.load()
                if max(im.width, im.height) <= 1568 and im.height <= 1200:
                    continue    # 小图: 不处理(按像素不按字节; 不缩尺寸的重编码只会降保真)
                if im.mode not in ('RGB', 'L'):
                    im = im.convert('RGB')
                ov = im.copy()
                ov.thumbnail((1568, 1568))
                if ov.size != im.size:   # 只有真缩了才写 _view; 尺寸不变的重编码只降保真(如 900x1300 窄长图)
                    ov.save(os.path.join(imgdir, stem + '_view.jpg'), 'JPEG', quality=85)
                tw = min(im.width, 2000)
                base = im.resize((tw, round(im.height * tw / im.width)), Image.LANCZOS) if tw < im.width else im.copy()
                if base.height > 1200:
                    n = math.ceil(base.height / 1200)
                    tile_h = math.ceil(base.height / n)
                    for i in range(n):
                        top = max(0, i * tile_h - (160 if i else 0))
                        bot = min(base.height, (i + 1) * tile_h + (160 if i < n - 1 else 0))
                        base.crop((0, top, tw, bot)).save(
                            os.path.join(imgdir, '%s_tile%d.jpg' % (stem, i + 1)), 'JPEG', quality=88)
        except Exception as e:
            warnings.append('图片 %s 缩图失败(%s), 请读原文件' % (fn, e))


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    src = os.path.abspath(sys.argv[1])
    if not os.path.exists(src):
        print('文件不存在: %s' % src)
        sys.exit(1)
    lower = src.lower()
    if lower.endswith('.xls'):
        print('.xls 老格式不支持, 请在 Excel 里另存为 .xlsx 后重试')
        sys.exit(2)

    warnings = []
    stem = safe_name(os.path.splitext(os.path.basename(src))[0])
    if len(sys.argv) > 2:
        outdir = os.path.abspath(sys.argv[2])
    else:
        outdir = os.path.join(tempfile.gettempdir(), 'xlsx_doc', stem)
        if os.path.isdir(outdir):  # 只清理自己临时目录, 用户指定的目录不动
            shutil.rmtree(outdir, ignore_errors=True)
    imgdir = os.path.join(outdir, 'images')
    os.makedirs(imgdir, exist_ok=True)

    try:
        sheet_infos = dump_sheets(src, outdir, warnings)
    except zipfile.BadZipFile:
        print('无法按 xlsx(zip) 解析: 文件可能损坏、已加密, 或是 .xls 改的后缀。'
              '加密文件请先另存为不加密版本')
        sys.exit(4)

    with zipfile.ZipFile(src) as zf:
        has_charts = any(n.startswith('xl/charts/') for n in zf.namelist())
        images = extract_images(zf, outdir, warnings)
    make_view_copies(imgdir, warnings)

    with open(os.path.join(outdir, 'summary.md'), 'w', encoding='utf-8') as f:
        f.write('# 提取结果: %s\n\n' % os.path.basename(src))
        f.write('- 源文件: %s\n' % src)
        f.write('- sheet 数: %d\n' % len(sheet_infos))
        f.write('- 导出图片: %d 张\n' % len(images))
        if has_charts:
            f.write('- **含图表(chart), 脚本未导出**, 需要时请用户提供截图\n')
        f.write('\n## sheet 一览\n\n')
        for idx, name, fname, tfname, n_cells, n_comments in sheet_infos:
            line = '- sheet %d `%s` → 坐标版 `%s` / 网格版 `%s` (%d 个非空单元格' % (idx, name, fname, tfname, n_cells)
            if n_comments:
                line += ', %d 条批注' % n_comments
            f.write(line + ')\n')
        if images:
            f.write('\n## 图片清单\n\n')
            for sname, pos, out, origin in images:
                f.write('- `images/%s` ← sheet[%s] %s 附近 (包内 %s)\n' % (out, sname, pos, origin))
        if warnings:
            f.write('\n## 警告\n\n')
            for w in warnings:
                f.write('- %s\n' % w)

    print('完成: %d 个 sheet, %d 张图片' % (len(sheet_infos), len(images)))
    print('输出目录: %s' % outdir)


if __name__ == '__main__':
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        sys.exit(3)
