# 单集模板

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
