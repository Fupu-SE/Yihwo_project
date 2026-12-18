# 虚无 · 150s（nihilism-150s）

1080×1920 / 30fps CFR / 无旁白（字幕即正文）/ 先锋主义·构成主义
字体：Microsoft YaHei（Noto Sans CJK SC 在 manimgx 下渲染「虚/无」会漏细竖线，已弃用）
成片：`../../虚无_150s_竖屏.mp4`（150.03s，4501 帧，CRF 16，4.2 MB）
母版：`out/raw-hq.mp4`（CRF 12 / preset slow），`assemble.py --crf 16` 归一成 CFR
raw（VFR，中间片）：`out/raw-vfr.mp4`，已由 `assemble.py` 归一为 CFR

## 文件

| 文件 | 作用 |
|---|---|
| `scene.py` | 13 镜主场景；硬切色场 + 巨型字 + 尺子/点阵装置 |
| `timeline.json` | 13 个 cue，与场景里的 `self.cue("sNN")` 对齐 |
| `DESIGN.md` | 视觉契约：四色、字阶、三带版面、运动规则 |
| `脚本分镜.md` | 逐镜脚本、分镜表、验收点 |
| `.../虚无 150s/原稿.txt` | 作者原稿（改稿底本） |
| `out/final-storyboard*.png` | 13 帧实帧分镜（交付前的版式确认） |
| `out/render.log` | 渲染日志 |
| `assets/cover.png` | S09 用的《中国大学生就业》封面（裁掉底部水印条） |
| `assets/students-silk.png` | S08 用的四人合影丝印版（红/墨/纸三色） |
| `assets/campus-duo.png`、`students-duo.png` | 备用拼贴素材（双色调，本轮未入片） |
| `工具/图片转双色调.py`、`工具/人物丝印.py` | 素材处理脚本（工作区通用） |

## 重跑

```powershell
# 出帧（几秒）
& "...\manimgx.exe" inspect scene.py Main -t 4,16,27,38,51,63,76,88,100,110,122,136,147

# 时间轴自检
node "<dsh-motion>/scripts/timeline-check.mjs" . --strict

# 成片
& "...\manimgx.exe" render scene.py Main -r 1080x1920 --fps 30 -o "..\..\虚无_150s_竖屏.mp4"
```

## 已知有意为之的 layout 警告

1. 色场按 8×14.22 满幅，0.3 出血已取消；S01 斜带越出画外（出血）；
2. S01 红斜带压在「大学生」字形之后（band 先画、字后画）；
3. S07 横杠穿过「我应当」——这就是"划掉"本身；
4. S13 红楔越出左下角（出血）。
