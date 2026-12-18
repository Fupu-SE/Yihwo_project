# 林枫熠火（姐姐）视频制作

B 站账号「林枫熠火」人文社科类视频的制作工作区：<https://space.bilibili.com/3707053000362595>
可以用于连接dsh以实现视频生产

## 规范

1. **所有生成视频的工具都要妥善放好。** 通用脚本统一放 `工具/`；某个项目专用的一次性调试脚本放该项目的 `调试脚本/`。根目录不再散落 `_*.py`。
2. **所有创立的视频项目都应该有自己独立的文件夹，命名规则：【名称】 【时间】。** 目录名 = 视频标题 + 时长，例如 `所有制 150s`、`辩证法与逻辑学 150s`。一个项目文件夹内自带成片、原稿、工程和素材，整包拷走就能独立重建。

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
│  └─ The People/             Tanulas 配乐专辑 mp3
├─ 工具/                      通用脚本
│  ├─ docx转纯文本.py           docx → 逐段纯文本（带样式名）
│  ├─ 检查图片尺寸.py           批量看 png 尺寸
│  ├─ 检查透明通道.py           查 png 是否存在全透明/无 alpha
│  └─ 检查表情包边框.py         抽查表情包四角与边缘像素
├─ 所有制 150s/
│  ├─ 所有制_150s_竖屏.mp4       成片（旁白版）
│  ├─ 所有制_142s_竖屏_音乐版.mp4  成片（音乐版）
│  ├─ 素材/                     封面.png、配乐 mp3、music.wav
│  └─ dsh-motion-projects/
│     └─ ownership-150s/        工程：scene.py、timeline.json、audio/、out/
└─ 辩证法与逻辑学 150s/
   ├─ 辩证法与逻辑学_150s_竖屏.mp4  成片
   ├─ 辩证法与逻辑学.docx         原稿
   ├─ 原文提取.txt                docx 提取的纯文本，改稿底本
   └─ dsh-motion-projects/
      └─ dialectics-logic-150s/
         ├─ scene.py、look.py、timeline.json、脚本分镜.md、DESIGN.md
         ├─ assets/、audio/、out/
         └─ 调试脚本/             一次性探针脚本（测量、排版、取色等）
```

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



