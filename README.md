# 动手学物理化学

按教材顺序，用生活现象、动手操作、动画推演、互动演示和短视频一起学习物理化学。

本仓库是系列内容的公开主仓库。文章、分镜、互动场景和视频制作源在这里维护。博客仓库保留自己的网站代码，并从本仓库的 `main` 分支同步 `editorial/physical-chemistry`。

## 内容范围

- 以教材章节为顺序组织内容
- 每篇文章从一个可以观察的现象进入
- 文章、视频和互动演示使用同一组事实、公式、数值和适用条件
- 书页层负责提出问题和回到教材
- 黑板层负责机制、推导和数量变化
- 每一集按可独立修改的内容片段保存时间线和素材关系

当前公开内容来自博客 `main` 在 2026 年 12 月 21 日的已提交版本，包含 947 篇文章、947 份分镜、4,315 个互动场景文件和 6 份白板数据文件。

## 目录

```text
editorial/physical-chemistry/
├── articles/       文章源稿
├── scenes/         互动演示源
├── storyboards/    视频分镜
└── whiteboard/     白板动画数据

episodes/
├── README.md       单集制作约定
└── _template/      新单集模板

tools/
└── validate-series.mjs  内容配对和公开范围检查
```

## 视频单集的编辑粒度

视频按内容片段保存。片段使用稳定的 `beat` 编号，时间码只是当前版本的定位信息。

```text
episodes/ep001-fx6-s0.1/
├── episode.yaml
├── timeline/beats.yaml
├── beats/beat-01-opening/
│   ├── beat.yaml
│   ├── scene.ts
│   ├── narration.wav
│   ├── captions.vtt
│   └── preview.mp4
├── assets-manifest.yaml
└── review/
```

修改第 45 秒时，先通过时间线找到包含该时间点的 `beat`，再修改这个片段的旁白、字幕、画面源或互动说明。画面时长保持一致时可以只替换片段。旁白时长发生变化时，需要检查相邻片段和转场。最终成片可以重新合成，其他片段无需重新生成。

大型视频、音频和连续帧不默认直接放进 Git 历史。公开前确认来源和再分发许可后，再按单集放入公开素材仓库、Release 或版本化对象存储。主仓库保存素材清单、版本、哈希和恢复方式。

## 参与方式

请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 和 [episodes/README.md](episodes/README.md)。涉及科学内容的修改，需要同时检查文章、分镜、字幕和视频片段的对应关系。

```sh
node tools/validate-series.mjs
```

## 博客同步

博客仓库的正式内容目录必须与本仓库 `main` 分支的 `editorial/physical-chemistry` 一致。

在博客仓库中运行下面的命令可以检查或同步内容。

```sh
npm run check:physical-chemistry-sync
npm run sync:physical-chemistry
```

同步脚本在发现博客目录存在未提交修改时会停止，保护正在编辑的草稿。正式修改从本仓库开始，再同步到博客仓库。

## 公开范围

本仓库只放经过公开审阅的文章、代码、分镜、互动场景和可公开素材。教材 PDF、扫描页、版权不明确的截图、私人原始资料、凭据和未确认可以再分发的第三方素材不放入仓库。

许可状态和每类文件的来源记录见 [LICENSES.md](LICENSES.md)。
