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

## 文件存放

源码、旁白文稿、时间线、风格定义与来源记录随 Git 维护。成片、封面、独立字幕按单集编号存入该仓库对应的 Google Drive 项目目录，从“视频成片与工程”进入。配音和工程备份单独保管，先确认目标目录的访问范围。避免把个人音轨、私有链接和凭据写入公开仓库。
