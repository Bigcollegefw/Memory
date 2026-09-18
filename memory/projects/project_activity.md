# 活动系统 Activity 双表结构 (全赛季通用)

> 活动配置核心: `autocode/Activity.lua`（策划表导出）。F10 开活动、正式活动列表、活动显隐判断都查这里。actId ≠ actType 是最容易混的点。

## 双 sheet 结构
| Sheet | 位置 (行号参考) | key | 语义 | 关键字段 |
|---|---|---|---|---|
| ActType | line 4 起 | actType (1001~1111+) | 活动**类型** | Split(是否赛季差异化), Comment |
| Activity | line 742 起 | actId (1~131) | 活动**实例**（一次开启的配置行） | ActType(指回类型表), Name(语言id), Image, ImgTitle, ListType, Priority, ShowType, NewServer, Close, CalendarBlock, ActDiscript |
| ListType | line 3263 起 | - | 列表类型枚举 | |

- 一个 actType 可对应多行 Activity 实例（`getActIdListByActType`）
- F10 开活动/正式活动列表遍历的都是 **Activity sheet**（`getAllAct()` = `GetContent("Activity")`，无过滤，Close=1 也会进 F10 列表）
- 新活动"列表里不出现"优先怀疑 Activity sheet 缺行，ActType 表有 ≠ 会显示

## 访问函数表 (autocode/Activity.lua 尾部)
| 函数 | 语义 |
|---|---|
| getAllAct() / getActConf(actId) | 取 Activity sheet 整表 / 单行 |
| getActTypeByActId(actId) | actId → actType |
| getActIdByActType / getActIdListByActType | actType → actId(列表) |
| getActName / getActBackgroundImg / getImgTitle | Name / Image / ImgTitle |
| getActListType / getActPriority | ListType / Priority |
| isCloseAct(actId) | Close==1 已关闭 |
| isActCommonShow(actId) | ShowType>0 常显 |
| isActHideWhenClose(actId) | ShowType==2 关闭时隐藏 |
| isPreShow(actId) | ShowPre==1 预告期显示 |
| isActHide(actId) | HideAct==1 隐藏 |
| isActShieldInCheckMode(actId) | Shield==1 送审屏蔽 |
| isSeasonDiffAct(actType) | ActType sheet Split==1 赛季差异化 |

## 活动开启机制
- 活动开启是**服务器行为**：GM 命令 `start_act <actId>,0,<持续秒数>` / `stop_act <actId>`（注意参数是 actId 不是 actType），客户端发完 3 秒后 `s_req_act_list()` 拉新列表
- 新活动要能开起来需要: ① Activity 表有行（策划导表） ② 服务端同款配置+玩法逻辑 ③ 协议进对应赛季 netpconf.lua
- autocode 表手改 lua 当时生效，但会被下次导表覆盖，正式流程走策划加行

## F10 调试面板链路
```
userDebug.lua (KeyCode 表, F10→qcf10) → qcf10.lua (基础按钮 f10_btn_config)
  → load_qcdata() → qcdata.lua (~4600 行 GM 工具合集, 按赛季/功能分堆)
  → "开活动▼"(≈3361) → create_act()(≈186) / "关活动" → stop_act()(≈201)
```
- qcdata.lua 里还有多个活动专属 GM 子页（如冠军服 championSrv_switch ≈4590），做活动调试先 grep qcdata.lua 找现成入口
- qcf11 是另一套 GM 面板（渠道/送审开关，见 [[project_channel_region]]）

## 相关会话
- [activity_2026-08-19_f10_start_act_1105.md](../sessions/activity_2026-08-19_f10_start_act_1105.md) — 1105 钓鱼大赛不在 F10 开活动列表：Activity sheet 缺 ActType=1105 行排查全过程
