# 辩证法与逻辑学 · 150s 竖屏

B站「林枫熠火」讲解片。原文 797 字精剪为 12 镜、150 秒，无音轨，字幕即正文。

## 成片

| 项 | 值 |
|---|---|
| 文件 | `out/dialectics-150s.mp4`（副本：`辩证法与逻辑学/辩证法与逻辑学_150s_竖屏.mp4`） |
| 画幅 | 1080×1920（9:16） |
| 帧率 | 30 fps · CFR · 4501 帧 |
| 时长 | 150.03 s |
| 音轨 | 无（配乐自行在剪辑软件里铺，建议 −26 LUFS 左右） |

## 文件

- `scene.py` — 全部画面（manimgx / Manim CE）
- `look.py` — 三张风格帧（只出帧）
- `DESIGN.md` — 视觉契约：四段式版面、语义色、姐姐用法
- `脚本分镜.md` — 12 镜分镜表与验收点
- `timeline.json` — 12 个 cue，唯一时间源
- `assets/char-close.png` `assets/char-open.png` — 全身图 + 墨线描边 + 轻投影，已按像素定位到整帧透明画布
- `assets/sister-*.png` — 描边后的素材；`assets/bust-*.png` — 早期半身版（已不用）

## 重建

```bash
node <dsh-motion>/scripts/timeline-check.mjs dialectics-logic-150s --strict
manimgx inspect scene.py -t 6,27,63,131 -o out/check.png
manimgx render scene.py -r 1080x1920 --fps 30 -o out/dialectics-150s.mp4
```

或直接用工具 `motion_frames` / `motion_render`（file 传项目名 `dialectics-logic-150s`）。

## 已知取舍

- 姐姐只有两张站姿图、没有骨骼：表演靠「嘴型切换 + 站位 + 字幕节奏」，没有手势动画；
- 图片元件在 manimgx 里恒绘制在最上层，所以版面刻意让她独占画面底部，不与文字重叠；
- `motion_render` 仍报 8 条 layout 提示，全部是 S02 与结尾**故意**用叉号压住「苏系辩证法？/西方逻辑学？」的划线，属预期；
- 无旁白，所以没有 `.srt`；字幕已烧录，文案与时间码在 `脚本分镜.md`。
