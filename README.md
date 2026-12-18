# 林枫熠火（姐姐）视频制作

B 站账号「林枫熠火」人文社科类视频的制作工作区：<https://space.bilibili.com/3707053000362595>

本仓库也可直接连接 DSH，用于视频生产。

## 规范

1. **所有生成视频的工具都要妥善放好。** 通用脚本统一放 `工具/`；某个项目专用的一次性调试脚本放该项目的 `调试脚本/`。根目录不再散落 `_*.py`。
2. **所有创立的视频项目都应该有自己独立的文件夹，命名规则：【名称】 【时间】。** 目录名 = 视频标题 + 时长，例如 `所有制 150s`、`辩证法与逻辑学 150s`。一个项目文件夹内自带成片、原稿、工程和素材，整包拷走就能独立重建。
3. **只把源码、原稿、素材、工程和成片提交到 Git。** `__pycache__/`、`.dsh-motion/`、工程内的 `out/`、`audio/master.wav`、`audio/premaster.wav`、`*.storyboard*.png` 等中间产物由 `.gitignore` 排除，仍保留在本地。
4. **单文件不超过 100 MB。** 超过 GitHub 限制的大文件只保留在本地（见下文「大文件」）。

## 目录

```
林枫熠火（姐姐）视频制作/
├─ README.md                 本项目组规范与目录说明（就是本文件）
├─ 核心提示词/                OC 人物设定与意识形态素材
│  ├─ 人物OC/                 林枫·熠火、林枫·福普 人物OC.yml
│  └─ 姐姐的意识形态/
├─ 素材库/                    跨项目共用素材
│  ├─ 姐-张嘴.png、姐-闭嘴.png   立绘（两个口型）
│  ├─ 林枫·熠火表情包/          16 张表情（红旗另有 jpg 版）
│  ├─ 人物恶搞图/
│  └─ 梅特涅参考/             参考帧图（原视频 梅特涅6625.mp4 仅本地保留）
├─ 工具/                      通用脚本
│  ├─ docx转纯文本.py           docx → 逐段纯文本（带样式名）
│  ├─ 检查图片尺寸.py           批量看 png 尺寸
│  ├─ 检查透明通道.py           查 png 是否存在全透明/无 alpha
│  └─ 检查表情包边框.py         抽查表情包四角与边缘像素
├─ 美学素材学习样本/           构成主义视频语法与样张
├─ 所有制 150s/
│  ├─ 所有制_150s_竖屏.mp4       成片（旁白版）
│  ├─ 所有制_142s_竖屏_音乐版.mp4  成片（音乐版）
│  ├─ 素材/                     封面.png、配乐 mp3、music.wav
│  └─ dsh-motion-projects/
│     └─ ownership-150s/        工程：scene.py、timeline.json、audio/ 等
├─ 辩证法与逻辑学 150s/
│  ├─ 辩证法与逻辑学_150s_竖屏.mp4  成片
│  ├─ 辩证法与逻辑学.docx         原稿
│  ├─ 原文提取.txt                docx 提取的纯文本，改稿底本
│  └─ dsh-motion-projects/
│     └─ dialectics-logic-150s/
│        ├─ scene.py、look.py、timeline.json、脚本分镜.md、DESIGN.md
│        ├─ assets/、audio/
│        └─ 调试脚本/             一次性探针脚本（测量、排版、取色等）
├─ 祛魅老大哥 120s/
│  ├─ 祛魅老大哥_120s_竖屏.mp4    成片
│  ├─ 封面.png、简介_歌词版.md
│  ├─ 素材/、dsh-motion-projects/qumei-120s/
│  └─ archive/qumei-avant-90s/   旧版 90s 原型（归档，不再维护）
├─ 虚无 150s/
│  ├─ 虚无_150s_竖屏.mp4          成片
│  ├─ 原稿.txt、封面.png、素材/
│  └─ dsh-motion-projects/nihilism-150s/
├─ 共产党宣言人物志 片头 15s/
│  ├─ 共产党宣言人物志_片头_10s*.mp4  各版成片
│  └─ dsh-motion-projects/manifesto-cast-open-15s/
├─ 尼古拉一世 人物志/           文案.md、NICHOLAS I.txt、任务要求.yml（制作中）
└─ 早期女装大佬，梅特涅 封面/   assets/、out/ 封面方案、调试脚本/（制作中）
```

### 项目一览

| 项目 | 成片 / 成果 | 工程目录 |
| --- | --- | --- |
| 所有制 150s | 旁白版、音乐版 2 支 mp4 | `ownership-150s` |
| 辩证法与逻辑学 150s | 150s 竖屏 mp4 | `dialectics-logic-150s` |
| 祛魅老大哥 120s | 120s 竖屏 mp4 | `qumei-120s` |
| 虚无 150s | 150s 竖屏 mp4 | `nihilism-150s` |
| 共产党宣言人物志 片头 15s | 多版片头 mp4 | `manifesto-cast-open-15s` |
| 尼古拉一世 人物志 | 中文文案、英文稿、写作要求 | 尚未建工程 |
| 早期女装大佬，梅特涅 封面 | 4:3 封面方案（多种风格） | 生成脚本在 `调试脚本/` |

## 新建一个视频项目

```
【名称】 【时长】/
├─ 成片 mp4
├─ 原稿（docx / 提取的 txt）
├─ 素材/                    本项目专用的封面、配乐等
└─ dsh-motion-projects/
   └─ <项目短名>/            工程根（motion.project.json、scene.py、timeline.json、assets/）
```

- 工程由 `motion.project.json` 与 `registry.json` 标识；`registry.json` 的 `workspace` 字段要指向 `【名称】 【时长】/dsh-motion-projects`。
- 渲染/出帧时给 `motion_frames` / `motion_render` 传**工程绝对路径**（工程不再挂在根目录的 `dsh-motion-projects` 下，按项目名查找会失败）。
- 共用素材一律进 `素材库/`，不要在项目里私藏一份；项目专用素材放本项目的 `素材/`。

## 大文件

`素材库/梅特涅参考/梅特涅6625.mp4` 约 106 MB，超过 GitHub 单文件 100 MB 的限制，因此没有提交到 Git，仅保留在本地；同目录的参考帧图已入库。若将来必须把它纳入仓库，请使用 Git LFS，或先压缩/切片到 100 MB 以下。

## 仓库

- 远端：<https://github.com/Fupu-SE/Yihwo>（private）
- 默认分支：`main`
