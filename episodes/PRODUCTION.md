# 从文章到成片，怎样改一处

[逐集进度](STATUS.md)　·　[讲解和画面风格](STYLE.md)　·　[共享参数](style.json)　·　[第一集完整示例](ep001-fx6-s0.1/studio/README.md)

## 先确定改的是哪一句

记下集号、版本、片中时间、听到的原话和期望的改动。整章连播与单集起点不同，优先给出集号和单集时码。例如“EP001 第 16 镜，针筒从 20 mL 压到 10 mL，补上等温后再读数”。进度表使用集号、教材节号、文章号三个编号。用 `python3 -B tools/series_status.py pcx-003` 可查到第二集。

每集只回答一个能观察的问题。先让观众猜，再说清保持什么、改变什么、测哪个量。用数值回答开头的问题，最后改变一个条件，检验结论还能否成立。旁白像在实验桌边跟朋友说话。给重要数字、单位和条件留一点时间，把句尾说完整。公式在屏幕上逐步展开。字号、颜色、停顿和响度沿用共享参数。

## 把文章和画面对起来

- 用同一份计算检查文章、动画和互动图。保留计算精度，到读数处才舍入。至少查起点、中间点、终点和一个不再适用的例子。
- 第一集用封口针筒。相同物质的量、温度恢复后，理想气体从 20 mL 压到 10 mL，绝对压强从 100 kPa 升到 200 kPa。两个状态的 pV 都是 2.0 J。若漏气、温度未恢复，或把表压当成绝压，就不能直接比较。
- 逐镜稿 `studio/script.tsv` 每行依次写预估秒数、口播和画面提示。字幕由实际声音切点确定。把 `studio/production.json` 中每章的首镜与正文二级标题按序配对。播放器时间从审定时间线计算。
- [时序校验](pipeline/contract.py)检查镜号、帧边界、字幕顺序、旁白和章节。第一集的测试会从 39 镜重新计算 9 个章节起点并对照公开播放器配置。

| 只改这一处 | 复用什么 | 重新检查什么 |
| --- | --- | --- |
| 错字、颜色或图形 | 原配音和其余镜头 | 改动镜头及前后切点，文章和互动图的同一标注 |
| 一句台词 | 其他镜头的原始录音 | 补录句、下游时间、字幕、章节和画面动作的节奏 |
| 实验条件、模型或单位 | 未受影响的素材 | 正文、口播、公式、图例、推算题与反例 |
| 标题或章节顺序 | 未变的演示和读数 | 正文二级标题、章节首镜、目录、字幕和网页跳转 |

## 单镜另存新版

[统一入口](../tools/revise.py)从仓库根目录运行。只看计划和跑合成数据回归不需要录音、字体或密钥。

~~~sh
python3 -B tools/revise.py 16 --plan
python3 -B tools/revise.py 16 --shot 11 --picture --plan
python3 -B tools/test_revise.py
~~~

制作时将上一版的私有 `master/` 和 `voice/` 放在本集 `renders/` 下，也可用 `--base` 指向含这两个子目录的独立备份。新版本默认放到 `renders/versions/版号`，已存在就停。下列命令分别演示不同改法，实际修片时选择适用的命令和递增的版号。

~~~sh
python3 -B tools/revise.py 16 --shot 11 --picture
python3 -B tools/revise.py 16 --shot 11 --caption
python3 -B tools/revise.py 16 --shot 11 --length
python3 -B tools/revise.py 16 --shot 11 --voice --silent
python3 -B tools/revise.py 16 --shot 11 --voice --take 11=pickup.wav
python3 -B tools/revise.py 16 --insert-after 18 --id 18a --take 18a=extra.wav
python3 -B tools/revise.py 16 --delete 18a
~~~

- 先改稿或画面，再点名。未点名的源码、数值、分句或时长改变时拒绝执行。改画面或插镜在 `studio/shots/11.py` 或 `18a.py` 定义 `frame(row,t,base)`，可调用 `base()` 复用旧画面，或用 `graphics.compose` 自绘。镜号小于十补零作文件名。前 16 集的旧共用绘图函数可以保留。13、16 集另核对分派表中各镜函数，其余旧集通过单镜文件覆盖原画。
- 插镜还需同名 JSON，包含 `title`、`seconds`、`spoken`、`drawing` 和可选的 `hold`。新增编号如 `18a`。删除章首前先将章节起点移交给保留镜头。已删除的镜号停用。时间线的 `id` 是连续播放位置，固定镜号依次取 `revisions.json` 的 `order`。插镜后合成副本另叠加角标和进度，不触碰原片段及原录音。
- 只改字幕时同步修改逐镜稿和 `beats.json` 对应分句的文字，保留起止时间。只改尾部停顿时编辑相应镜的帧数，工具重排所有起点，拒绝裁掉非零采样。更改共用代码后，旧镜头沿用原片段。若确需刷新所有画面，另行显式指定 `--all-pictures`。
- 先用 `--silent` 输出校读片。配音时用 `--take 镜号=文件` 导入 WAV。仅在作者已授权并通过无声自查后，可改用 `--record` 调用既有合成服务，可能计费。只提交点名镜头的旁白。提供 `--model` 和 `--second-model` 可用本地双模型对齐。`--edit` 可指定以镜号为键的剪辑单，含 `tempo`、`phrases`、`cuts_seconds`、`gain_db`。整轨增益不随补录调整。第 1 集旧版尚无固定增益，首次迁移需显式设置 `--master-gain`。
- 一次改多镜可组合 `--picture-ids 8 10 11 16 --voice-ids 10` 等选项。新集从单集模板和 `--new --silent` 开始，各镜单列画面、配音与配置，复用公共管线。渲染解释器与语音环境不同时，指定 `--draw-python`。
- 输出含 `compare.html`、`changes.json`、`clips/镜号.mp4`、`master/`、`voice/` 和新时间线。用 `--at 13=.07` 选择镜内对照帧的位置。先看对照页和片段，再看整片。通过后用 `python3 -B tools/revise.py 16 --accept 新版目录` 接收文稿、配置与时间线。只提交公开范围的文件。旧版从对应提交和私有备份取回。

如只需降低原录音中一小段停顿的底噪，先听清起止，再用 `--voice-ids 11 34 --edit episodes/ep001-fx6-s0.1/studio/pauses.json` 指定镜号和[镜内区间](ep001-fx6-s0.1/studio/pauses.json)。`quiet_gaps` 的单位为秒，每段 0.025 至 1 秒，不得交叠或越出该镜。只在原基线上做一次，不能再叠加补录、增益或变速。原始录音、时序、增益和其余采样保留。第 1 集初次迁移使用 `--master-gain 7.95`，后续沿用修订记录。

### 三次独立演练

2026-12-31，以 v2.0.0 为基线分别另存。每项都核对逐镜 SHA-256、整片解码、内嵌章节和字幕，全部生成带声小片。画面按角标叠加前的源片段比对，混音前采样逐镜切块核对。

| 操作 | 与原版相同 | 其余结果 |
| --- | --- | --- |
| EP013 镜 13 只改画面 | 18 段画面、19 份录音、19 段 PCM、整轨 WAV 和成片 AAC | 6,847 帧，−16.1 LUFS，−2.0 dBTP |
| EP016 镜 10 改一句，并把对应画面单位改成“段” | 19 段画面、19 份录音、19 段 PCM 和其余增益 | 镜 11 起前移 35 帧，−16.2 LUFS，−1.9 dBTP |
| EP016 镜 18 后插 18a | 原 20 段画面、原 20 份录音和文件名、原 20 段 PCM 和所有原增益 | 插入 358 帧，镜 19、20 后移 358 帧，−16.2 LUFS，−1.9 dBTP |

这些是独立演练，正式修片另存。10 集原有的旧格式记录保留在各集 `timeline/revisions-v1.0.0.json`。

## 在公开仓库复算

从仓库根目录执行。以下命令无需密钥、原声或联网，使用 Python 3.10+ 和 Node.js 22+。

~~~sh
python3 -B tools/check.py
python3 -B tools/test_series_status.py
node tools/validate-series.mjs
node tools/test_locate_public.mjs
python3 -B episodes/ep001-fx6-s0.1/studio/test_studio.py
(cd episodes/ep001-fx6-s0.1 && python3 -B ../pipeline/timeline.py)
~~~

[集号表](../tools/course_chapters.py)可以单独导出第一章或第二章。运行 `python3 -B tools/course_chapters.py 1` 查看第一章。播放器的[定位函数](../tools/gas-locate.mjs)接受集号、镜号和句号，或接受 SRT 时码和跨句原文。它还支持按口语发音查找数值和单位。

## 在授权制作环境中补录

[共享制作脚本](pipeline)从当前单集目录读取设置。渲染、封面和计算按单集设计，第一集保留了独立的 [studio](ep001-fx6-s0.1/studio)。第 1–16 集的[逐镜工程索引](README.md#已配音的逐镜工程)可直接查看制作脚本和时间线。重建带声成片还需要对应的私有工程。独立音轨、批次录音、筛选记录和含声音的归档都保存在本地 `renders/` 或对应的私有备份中。

1. [分批录音](../tools/gas_record.py)按口播列生成录音计划。以已备齐第五集工程为例，`python3 -B tools/gas_record.py 5 --shots 3 8 --take 2 --batch-pickups` 只预览两个镜头的补录。原录次保留。实际合成需要额外指定生成选项、授权音色和本地配置，可能计费。
2. [逐镜对齐](../tools/gas_align.py)使用本地 SenseVoice 和可选的 Paraformer。对照录音摘要、起止点及原句，再选用新录次。检查相邻未改镜头的声音摘要。用[逐句检查](../tools/gas_listen.py)复查数字、单位和读音，识别结果用于定位需要回听的片段。
3. [合成旁白](pipeline/voice.py)、[画面](pipeline/graphics.py)、[成片](pipeline/finish.py)、[质检](pipeline/qc.py)共用时间线。复测 1920 × 1080、30 fps、48 kHz，检查头尾、整片解码、响度、章节和独立 SRT、VTT。需要网络播放版时再执行[压制](pipeline/web.py)。
4. 先在项目附件夹以新版本归档，回读文件大小和 SHA-256，在空目录验证可恢复。经授权公开后，同一版文章和视频一起上线。给网站播放的文件仅含成片、封面和两种字幕。保留旧版以便复核。

安装 NumPy 与 pypinyin 后，执行 `python3 -B tools/test_gas_audio.py` 和 `python3 -B tools/test_gas_listen.py` 可用合成数据测试补录与逐句检查。实际录音需要 google-genai，本地识别另需 sherpa-onnx 和相应模型。视频制作环境见第一集制作说明。

## 无声校读也能单改一镜

首轮用 `--new --silent`。独立复看后，用 `--accept` 接收已检查的稿件与 `timeline/*-silent.json`。每镜单独记录画面、说词、时间、字幕和原片段的 SHA-256。校读片没有录音或混音，不能用来替换已有配音版。使用 Python 3.12 或 3.13，画面渲染器可另选。

```bash
# 在最新校读稿上预览第 4 镜的画面改动
python3 -B tools/revise.py 17 --silent --shot 4 --picture --plan
# 原版目录含 master/timeline.json 和不可改写的逐镜 MP4
python3 -B tools/revise.py 17 --silent --base 原版目录 --shot 4 --picture
```

版本号的 rc 序号自动加一。更改说词时，在 `--silent` 下加 `--voice-ids 镜号` 只重排点名镜的字幕和时长，不录音。未点名片段必须与旧版逐字节相同。用对照页确认修改，再接收新版。旧校读版可从对应提交和私有原件恢复。

配音服务限流或授权异常时保留已录原件并暂停配音，先继续后续校读。配音恢复后先核对原件与现稿，再用 `--new` 建立首个有声版。使用 `--take` 逐镜导入已有录音，其余按本人授权范围补录。接收有声版时保留校读版的历史时间线，后续以配音版为基线。
