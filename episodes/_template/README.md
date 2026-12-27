# 单集模板

复制前先读[视频风格指南](../STYLE.md)。共享参数来自 [style.json](../style.json)，每集单独填写主问题、装置、可控变量、计算条件及片尾答案。

复制这个目录建立新的一集。目录名使用稳定的 `episode-id`，不要把版本号写进内容 ID。

```text
<episode-id>/
├── episode.yaml
├── article-link.md
├── storyboard.md
├── timeline/beats.yaml
├── beats/
├── assets-manifest.yaml
├── renders/
└── review/
```

每个 `beat` 应该能独立说明自己的时间范围、文章段落、旁白、字幕、画面源和验收状态。
