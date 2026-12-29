# 单集视频制作

每集视频与一篇博客文章一一对应。文章和视频共用同一组标题、教材定位、例子、公式、数值、条件和结论。

查每集对应哪篇文章、成片时长和发布状态，先看[主线进度](STATUS.md)。补充阅读沿用原文号。改台词、重画一镜、复核读数或导出字幕，见[制作与局部修订](PRODUCTION.md)。

## 系列风格

先看[视频风格指南](STYLE.md)，再用[共享参数](style.json)设置颜色、字体、字幕、停顿和响度。第一集的[制作脚本](ep001-fx6-s0.1/studio/README.md)给出了可复现的例子。后续各集沿用讲解方式，按内容单独安排镜头和切点。

## 单集目录

```text
episodes/<episode-id>/
├── episode.yaml
├── article-link.md
├── storyboard.md
├── timeline/beats.yaml
├── beats/<beat-id>/
│   ├── beat.yaml
│   ├── scene.*
│   ├── narration.*
│   ├── captions.vtt
│   └── preview.mp4
├── assets-manifest.yaml
├── renders/
└── review/
```

大型素材可以放在单独的公开素材位置。`assets-manifest.yaml` 需要记录素材来源、版本、许可证、SHA-256 和获取方式。

## 修改某个时间点

时间码只用于在当前版本中找到片段。正式修改使用 `beat-id`。

```text
00:00:42.800–00:00:48.600  ->  beat-08-pressure-drop
```

画面或标签的修改可以重新渲染一个片段。旁白修改需要同时更新旁白、字幕和文章或分镜中的对应内容。片段时间变长或变短时，要检查前后片段的边界和转场。

## 公开样例 · 第一集

第一集的文章和分镜仍然保存在 `editorial/physical-chemistry` 中。

- 文章位于 `editorial/physical-chemistry/articles/pcx-001.mdx`
- 分镜位于 `editorial/physical-chemistry/storyboards/pcx-001.md`
- 视频编号为 `ep001-fx6-s0.1`

[第一集工程](ep001-fx6-s0.1/README.md)用一份逐镜稿、一份[时间线](ep001-fx6-s0.1/timeline/beats.json)和可按镜头编号执行的绘图脚本保存 39 个片段。时间线中的数字 16 对应 `beat-16`。只需源文件就能检查字幕、预览画面和重绘单镜。

## 已配音的逐镜工程

从 [主线表](STATUS.md) 找标题和集号，以下链接直接打开口播原稿、动画及实际时间线。第 1 集以公开版为准，第 13 集只列新版。第 2–15 集的旧博客文章不能用来校验私有成片，按审读版章节查回原稿。第 16 集等待作者审听。

| 集号 | 教材节号 | 同步稿号 | 逐镜稿 | 动画 | 片内时码 | 章节 |
| --- | --- | --- | --- | --- | --- | --- |
| EP001 | §0.1 | pcx-001 | [39 镜](ep001-fx6-s0.1/studio/script.tsv) | [画面](ep001-fx6-s0.1/studio/art.py) | [163 句](ep001-fx6-s0.1/timeline/beats.json) | [9 章](../editorial/physical-chemistry/videos/pcx-001.json) |
| EP002 | §0.2 | pcx-003 | [25 镜](ep002-fx6-s0.2/studio/script.tsv) | [画面](ep002-fx6-s0.2/studio/art.py) | [106 句](ep002-fx6-s0.2/timeline/beats.json) | [7 章](ep002-fx6-s0.2/timeline/chapters.json) |
| EP003 | §0.3 | pcx-004 | [28 镜](ep003-fx6-s0.3/studio/script.tsv) | [画面](ep003-fx6-s0.3/studio/art.py) | [127 句](ep003-fx6-s0.3/timeline/beats.json) | [7 章](ep003-fx6-s0.3/timeline/chapters.json) |
| EP004 | §0.4 | pcx-005 | [30 镜](ep004-fx6-s0.4/studio/script.tsv) | [画面](ep004-fx6-s0.4/studio/art.py) | [121 句](ep004-fx6-s0.4/timeline/beats.json) | [7 章](ep004-fx6-s0.4/timeline/chapters.json) |
| EP005 | §1.1 | pcx-006 | [25 镜](ep005-fx6-s1.1/studio/script.tsv) | [画面](ep005-fx6-s1.1/studio/art.py) | [104 句](ep005-fx6-s1.1/timeline/beats.json) | [7 章](ep005-fx6-s1.1/timeline/chapters.json) |
| EP006 | §1.2 | pcx-013 | [24 镜](ep006-fx6-s1.2/studio/script.tsv) | [画面](ep006-fx6-s1.2/studio/art.py) | [102 句](ep006-fx6-s1.2/timeline/beats.json) | [7 章](ep006-fx6-s1.2/timeline/chapters.json) |
| EP007 | §1.3 | pcx-014 | [24 镜](ep007-fx6-s1.3/studio/script.tsv) | [画面](ep007-fx6-s1.3/studio/art.py) | [108 句](ep007-fx6-s1.3/timeline/beats.json) | [7 章](ep007-fx6-s1.3/timeline/chapters.json) |
| EP008 | §1.4 | pcx-017 | [23 镜](ep008-fx6-s1.4/studio/script.tsv) | [画面](ep008-fx6-s1.4/studio/art.py) | [106 句](ep008-fx6-s1.4/timeline/beats.json) | [6 章](ep008-fx6-s1.4/timeline/chapters.json) |
| EP009 | §1.5 | pcx-021 | [23 镜](ep009-fx6-s1.5/studio/script.tsv) | [画面](ep009-fx6-s1.5/studio/art.py) | [102 句](ep009-fx6-s1.5/timeline/beats.json) | [6 章](ep009-fx6-s1.5/timeline/chapters.json) |
| EP010 | §1.6 | pcx-022 | [23 镜](ep010-fx6-s1.6/studio/script.tsv) | [画面](ep010-fx6-s1.6/studio/art.py) | [109 句](ep010-fx6-s1.6/timeline/beats.json) | [7 章](ep010-fx6-s1.6/timeline/chapters.json) |
| EP011 | §1.7 | pcx-025 | [23 镜](ep011-fx6-s1.7/studio/script.tsv) | [画面](ep011-fx6-s1.7/studio/art.py) | [106 句](ep011-fx6-s1.7/timeline/beats.json) | [6 章](ep011-fx6-s1.7/timeline/chapters.json) |
| EP012 | §1.8 | pcx-029 | [22 镜](ep012-fx6-s1.8/studio/script.tsv) | [画面](ep012-fx6-s1.8/studio/art.py) | [106 句](ep012-fx6-s1.8/timeline/beats.json) | [7 章](ep012-fx6-s1.8/timeline/chapters.json) |
| EP013 | §1.9 | pcx-033 | [19 镜](ep013-fx6-s1.9/studio/script.tsv) | [画面](ep013-fx6-s1.9/studio/art.py) | [100 句](ep013-fx6-s1.9/timeline/beats.json) | [6 章](ep013-fx6-s1.9/timeline/chapters.json) |
| EP014 | §1.10 | pcx-035 | [23 镜](ep014-fx6-s1.10/studio/script.tsv) | [画面](ep014-fx6-s1.10/studio/art.py) | [107 句](ep014-fx6-s1.10/timeline/beats.json) | [7 章](ep014-fx6-s1.10/timeline/chapters.json) |
| EP015 | §1.11 | pcx-036 | [23 镜](ep015-fx6-s1.11/studio/script.tsv) | [画面](ep015-fx6-s1.11/studio/art.py) | [112 句](ep015-fx6-s1.11/timeline/beats.json) | [7 章](ep015-fx6-s1.11/timeline/chapters.json) |
| EP016 | §2.1 | pcx-037 | [20 镜](ep016-fx6-s2.1/studio/script.tsv) | [画面](ep016-fx6-s2.1/studio/art.py) | [124 句](ep016-fx6-s2.1/timeline/beats.json) | [6 章](ep016-fx6-s2.1/timeline/chapters.json) |

### 怎样复核和局部修改

- 运行 `python3 -B tools/check.py`。程序从主线表读取各集状态，检查已有版本的逐镜稿、分句、帧数和章节。无声稿与配音稿各用自己的时码。发布版另查博客章节，尚未公开的正文留在私有资料中。
- 第 2–12、14–15 集以本人保存的各集原工程为准。逐镜稿每行是一镜，三列依次为估时、旁白、画面。校改时用集号和镜号定位。原始录音、逐镜音轨、文章、互动图和制作包从项目私有附件查找。第 5–12、14–15 集的 `timeline/revisions.json` 记录各镜素材摘要及对应字幕号，沿用第一次交付的 v1.0.0。按规范化 JSON 的 UTF-8 字节计算摘要，键排序，不转义汉字，分隔符之间不加空格。
- 上述 13 集都能在单集目录执行下方命令。前两项只需 Python 3.10+。预览还需 Pycairo 和系列字体。每集的封面和字幕会写入本地 `renders/master/`。已归档的私有版本要先复制到新目录再改。
- 第 5–12、14–15 集可用 `python3 -B ../pipeline/gasclips.py --plan` 查看需要重画的片段。共享黑板已修正零长度黄线。重画会采用这项修正，之前归档的 10 集成片仍保留原样。需要重现旧版时使用对应备份的依赖和分段。单独验证第 13 或 16 集先看[第 13 集说明](ep013-fx6-s1.9/README.md)和[第 16 集说明](ep016-fx6-s2.1/README.md)。

```sh
cd episodes/ep005-fx6-s1.1
python3 -B studio/test_studio.py
python3 -B ../pipeline/timeline.py --export
python3 -B studio/art.py check
python3 -B studio/cover.py
```

## 文件存放

源码、旁白文稿、时间线、风格定义与来源记录随 Git 维护。成片、封面、独立字幕按单集编号存入该仓库对应的 Google Drive 项目目录，从“视频成片与工程”进入。配音和工程备份单独保管，先确认目标目录的访问范围。避免把个人音轨、私有链接和凭据写入公开仓库。
