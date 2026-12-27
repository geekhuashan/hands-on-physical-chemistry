# 第一集制作与复核

在仓库的 `episodes/ep001-fx6-s0.1` 目录运行下列命令。脚本按自身位置查找输入，输出放在 Git 忽略的 `renders/` 中。默认全程离线。

[第一集章节和算例](../README.md) · [系列风格](../../STYLE.md) · [共享参数](../../style.json) · [逐镜稿](script.tsv)

## 先看画面和字幕

检查时间线和导出字幕只需 Python 3.11 以上版本。逐镜稿每行依次为预估秒数、旁白正文和画面提示。第 16 行对应 `beat-16`。第一版实际时间由 `timeline/beats.json` 记录，起点以整集为准，字幕起止秒数相对镜头开头。

```sh
python3 studio/test_studio.py
python3 studio/timeline.py --export
```

预期为 39 镜、13,968 帧、465.600 秒、163 条字幕和 9 章。导出的 `renders/reference/ep01.srt` 与 `ep01.vtt` 可独立使用。

画面需要 Pycairo、Noto Sans CJK SC、Noto Serif CJK SC 和 DejaVu Sans。合成视频需要系统提供 FFmpeg、ffprobe 和 libx264 编码器。音轨处理另需 NumPy。以下命令适用于已装好系统字体与 Cairo 的 Python 环境。

```sh
python3 -m pip install numpy pycairo
python3 studio/cover.py
python3 studio/art.py check
python3 studio/art.py 16
```

封面位于 `renders/master/cover.png`。`check` 在每镜 25% 和 85% 位置各取一帧，生成 78 张预览图，放在 `renders/master/previews/`。检查时也会扫描各条字幕的字体覆盖范围。第三条绘图命令生成带字幕的无声片段 `renders/master/16.mp4`。第一次运行可直接读取公开时间线。有本地新配音时，绘图脚本优先读取 `renders/master/timeline.json`。

## 离线重建有声版

在有权使用配音文件的前提下，将单声道 PCM WAV 按镜头放入 `renders/voice/01.wav` 至 `39.wav`。一镜一条，不需要按字幕切成 163 条。原版工程包使用相同的输入布局。从原版备份中只取回录音和校验表，避免覆盖当前脚本。下面的 `episode-backup.zip` 代表本地的原版备份文件名。

```sh
unzip -n episode-backup.zip 'renders/voice/??.wav' renders/audio-sha256.txt
sha256sum -c renders/audio-sha256.txt
```

然后依次运行。原版制作用 Python 3.12 和 3.13、Pycairo 1.27.0、FFmpeg 7.1.5。系统字体、编码器和数值库版本可能影响逐字节比较。

```sh
python3 studio/voice.py
python3 studio/art.py all
python3 studio/cover.py
python3 studio/finish.py
python3 studio/publish.py
```

| 文件 | 作用 |
| --- | --- |
| `voice.py` | 处理噪声频段、长停顿、语速与首尾淡化，按每帧 1600 个样本拼接 48 kHz 旁白。输出独立 WAV、逐句索引、时间线、SRT 和 WebVTT。 |
| `art.py`、`cover.py` | 由同一套器物、色板和文字规则生成镜头与封面。每个 MP4 片段含烧录字幕。 |
| `finish.py` | 检查镜头帧数与音轨长度，无损拼接视频流，写入 9 章，按 −16 LUFS、−1.5 dBTP 目标处理人声，输出 H.264/AAC 成片。 |
| `publish.py` | 在本地逐帧解码，核对章节、时长、两种字幕和逐句索引。只在提供新目录时复制文件，始终不联网。 |

默认成片为 `renders/master/ep01.mp4`。运行 `python3 studio/publish.py renders/review-01` 即可得到成片、封面、两种字幕和 SHA-256 校验表。需要备份原始音轨时运行 `python3 studio/finish.py --archive`，再运行 `python3 studio/publish.py renders/private-01 --private`。两个示例导出目录都应为新目录。含个人音轨的 ZIP 与独立 WAV 只放在有权访问的私有存储中。

## 只改一镜

1. 根据[章节索引](../README.md)找到镜头，核对文章、分镜、`script.tsv` 的旁白列和绘图函数。预估秒数与画面提示供制作时参考。
2. 改配音后先执行 `python3 studio/voice.py`。原版的语速、特殊断句和手工切点记录在 `overrides.json`。校验表与原版相符时，替换过的录音会重新自动对齐，其余原录音保留手工切点。用 `--auto` 可对所有镜头重新估算。自动对齐按发声和停顿估算，仍需试听确认。
3. 对比新旧的字幕和帧数。只改变第 16 镜且其余片段已就绪时，可运行 `python3 studio/art.py 16`。字幕已烧录，即便总时长不变，也要重绘字幕有改动的镜头。修改共享颜色、字体时重绘所有镜头和封面。
4. 重跑合成和本地验收。保留旧时间线，审定新版后再将新时间线纳入版本管理，并更新集信息和来源清单。

## 可选的 Gemini 配音

只有使用自己创建或被授权的音色时才启用。通过安全环境注入 `GEMINI_API_KEY`，另提供 `GEMINI_VOICE_NAME` 或 `GEMINI_VOICE_ID`。有 ID 时优先使用，否则按名称查找已授权的 replicated 音色。公开代码不保存个人音色名、ID 或凭据。

```sh
python3 -m pip install google-genai==3.12.0
python3 studio/gemini_tts.py
python3 studio/gemini_tts.py --generate --only 08
```

第一条 Python 脚本命令只检查本地配置。带 `--generate` 的命令才会向 Google 发送指定镜头的正文，并可能产生费用。模型为 `gemini-3.8-flash-tts`，接口为 v1beta 的 `interactions.create`。输出到 `renders/synthesized/`，跳过已存在的 WAV。试听合格后再选用这些音轨。批量合成需明确指定 `--generate --all`。改稿后先把旧的试听件另存，避免复用旧文案。

配音指导写在系列风格中，合成请求只传旁白正文。更换音色或自行录音时，记得在 `art.py` 的片尾和来源清单中同步更新署名。

## 博客播放版

在有权使用本集母版及其整轨旁白的环境里，先核对本地成片与实际时间线，再导出到新的空路径。

~~~sh
python3 studio/web.py renders/web-v1
~~~

播放版保持原画幅、帧率、镜头、九个章节和全部字幕。视频采用 H.264 两遍编码，音频由原始 WAV 按母版响度目标编码为单声道 AAC。检查 25 MiB 上限、时间线、音画时长和完整解码。输出仅有 ep01.mp4、cover.png、ep01.srt、ep01.vtt，脚本不联网。发布前按本集授权范围核对这四个文件和校验值。

[章节表](../../../editorial/physical-chemistry/videos/pcx-001.json)关联成片的镜头起点、章名和正文标题。调整镜头、字幕或文章结构后，运行上面的离线测试，复核分镜与场景版本，再更新来源清单和博客。发布时只同步已核对的文章目录和播放版文件，保留原始 WAV、逐镜音轨和工程的私有权限。
