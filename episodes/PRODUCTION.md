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

单镜修订的统一命令还没做好，要求和演练见[任务单第 1 步](../docs/HANDOFF.md)。在那之前，改动后要逐镜比对，确认没点名的镜头画面和声音都没变。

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
