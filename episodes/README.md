# 单集视频制作

每集视频与一篇博客文章一一对应。文章和视频共用同一组标题、教材定位、例子、公式、数值、条件和结论。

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

## 当前第一集

第一集的文章和分镜仍然保存在 `editorial/physical-chemistry` 中。

- 文章位于 `editorial/physical-chemistry/articles/pcx-001.mdx`
- 分镜位于 `editorial/physical-chemistry/storyboards/pcx-001.md`
- 视频编号为 `ep001-fx6-s0.1`

第一集的可公开视频素材会在来源和许可审阅完成后，按本目录约定补入。
