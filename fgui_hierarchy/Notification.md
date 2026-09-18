# Notification  `17dmpgyu`

## Assets

- **Atlas**: ``
- **Image**: `bg_pmd`, `bg_pmd_xiwen`, `btn_close`, `btn_close2`

---

## Banner  `uv07i`

ctrl: `Type`[常规,檄文]
trans: `in` `out`
- extGLoader `iconBg`  · icon=17dmpgyum7wjl · xy=634,144 wh=624x74 · gear=Icon:Type · rel→
- Graph `effect1`  · data=uiEffect=12087 · xy=666,145 wh=0x0
- Component `BannerContent`  · xy=625,147 wh=482x50 · gear=XY:Type,Size:Type · rel→  · ctrl: `Type`[常规,檄文]
  - Graph `n1`  · xy=0,-1 wh=450x52 · rel→BannerContent
  - Component `BannerContent`  · xy=-294,25 wh=1025x50  · ctrl: `Type`[常规,檄文]
    - RichTextField `text`  · xy=0,25 wh=1025x50 · gear=Color:Type
- Button `n12`  · xy=864,130 wh=34x33 · gear=Disp:Type[常规] · rel→BannerContent  · ctrl: `button`[up,down]
  - Image `n0`  · xy=6,6 wh=23x21 · gear=Disp:button[up]
  - Image `n2`  · xy=6,6 wh=23x21 · gear=Disp:button[down,3]

---

## ButtonClose  `g0dyq`

ctrl: `button`[up,down]
- Image `n0`  · xy=6,6 wh=23x21 · gear=Disp:button[up]
- Image `n2`  · xy=6,6 wh=23x21 · gear=Disp:button[down,3]

---

## ButtonClose_02  `q7bpu`

ctrl: `button`[up,down,over,selectedOver]
- Image `n0`  · xy=0,0 wh=23x21 · gear=Disp:button[up,over] · rel→
- Image `n1`  · xy=0,0 wh=23x21 · gear=Disp:button[down,selectedOver] · rel→

---

## ComBannerContent  `f8swr`

ctrl: `Type`[常规,檄文]
- RichTextField `text`  · xy=0,25 wh=1025x50 · gear=Color:Type

---

## textCom  `855zm`

ctrl: `Type`[常规,檄文]
- Graph `n1`  · xy=0,-1 wh=450x52 · rel→
- Component `BannerContent`  · xy=-294,25 wh=1025x50  · ctrl: `Type`[常规,檄文]
  - RichTextField `text`  · xy=0,25 wh=1025x50 · gear=Color:Type

---

