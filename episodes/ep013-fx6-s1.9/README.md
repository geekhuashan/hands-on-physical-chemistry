# 第十三集　两百个大气压压不出液态空气，空调凭什么？

改版 v2，19 镜，无声片约 4 分 04 秒。2026-12-29 经 eric 看过并认可，是后续各集的[模板](../DIRECTION.md)。**待录制新版旁白、审听，成片未发布。** v1.0.0 仍保存在私有归档。

| 文件 | 内容 |
| --- | --- |
| [script.tsv](studio/script.tsv) | 逐镜旁白和画面，配音以此为准 |
| [cut.py](studio/cut.py) | 19 镜动画。字幕分句写在 `SHOTS16`，动画按句序触发 |
| [art.py](studio/art.py)、[model.py](studio/model.py) | 第一版的绘图零件和范德华氮气模型 |
| [production.json](studio/production.json) | 标题、封面字、六个章节及正文小标题 |
| [beats-silent.json](timeline/beats-silent.json) | 无声片时间线，按字数估算 |
| [release.py](studio/release.py) | 检查已审分句、生成实测时间线、渲染、合成与复核 |
| [check_overlay.py](studio/check_overlay.py) | 按同一时刻对比无声标记与片尾授权区域以外的画面 |
| [backup.py](studio/backup.py) | 私有打包、逐句无损分轨、空目录重建 |
| [practice.json](studio/practice.json) | 110 K 共存平台的体积分数练习，定位到第 6 镜 |

## §1.9 课本子标题去哪儿了

| 第六版上册 | 视频 | 配套文章及待定事项 |
| --- | --- | --- |
| 气体与液体的等温线，52–54 页 | 4–12 镜从推活塞、气液平衡到圆顶全图，14–18 镜解释室温反例与冷凝 | 用氮气重现课本图 1.18 的读图次序。补两相占比、临界密度条件和二氧化碳史料插画 |
| van der Waals 方程式的等温线，54–57 页 | 13 镜把图 1.19 的波浪换成平台，收至拐点 | 三个实根、等面积求平台、两次求导、用临界参数反求 a 和 b、模型偏差 |
| 对比状态和对比状态定律，57 页 | 已审第 13 集没有这一段 | 第六段列对比量和方程。要不要在第 14 集补讲，等 eric 看复查表后定 |

## 重画

需要 Python、numpy、pycairo、ffmpeg 和 Noto CJK 字体。在本目录运行，结果写到 `renders/v2/`。

~~~sh
python3 -B studio/cut.py list             # 时间线
python3 -B studio/cut.py stills 20,55,95  # 每镜三张静帧
python3 -B studio/cut.py shot 8 12        # 只渲染第 8、12 镜，无声
~~~

配音后，把实际起止时间写成与 `beats-silent.json` 相同的结构，用 `EP13_BEATS=文件路径 EP13_FINAL=1` 重画。`EP13_FINAL` 会去掉右上角“无声校读版”。`start` 单位为秒，`frames` 为该镜帧数，`cues` 为镜内的起、止秒数和文字。只能改时间，分句数量、顺序和文字不能变。

## 配音时留意

- 正式渲染仅去掉右上角校读标记，第 19 镜补上“旁白采用花衫本人授权的 AI 复刻音色”。
- 第 2、5、6、11 镜的停顿是给观众看和猜的，别被自动裁剪压掉。
- 重录时间变化较大时，重看第 8、11、13 镜，这三镜的动作跟句子贴得最紧。

## 私有配音与复测

先在本目录运行下列离线检查。前两个命令只用标准库，画面对比还需要本页所列的绘图库。准备步骤对照已审稿、100 句字幕和动画触发次序，保留已存在的剪辑参数。运行测试无需访问账号。

~~~sh
python3 -B studio/test_studio.py
python3 -B studio/release.py prepare
python3 -B studio/check_overlay.py --silent
~~~

在仓库根目录运行分批预览。以下预览不联网。按[制作与复核](../PRODUCTION.md)使用已授权音色生成录次，原始录音留在本集私有目录。录齐后用本机两套识别模型对齐，回听每个待核片段，再测量 AAC 混音。模型目录由本机指定。

~~~sh
python3 -B tools/gas_record.py 13 --max-chars 360
python3 -B tools/gas_align.py 13 --model "$SENSE_MODEL" --second-model "$PARA_MODEL" --update --apply
python3 -B tools/gas_listen.py 13 --model "$SENSE_MODEL" --second-model "$PARA_MODEL" --details
python3 -B tools/gas_mix.py 13 --save
~~~

回到本集目录。确认分句和停顿后将实测时间写入 timeline。已有时间线不一致时停止，复制工程另存版本再修订。技术核验通过仍需 eric 审听。

~~~sh
python3 -B studio/release.py accept
python3 -B studio/release.py render --jobs 3
python3 -B studio/release.py mux
python3 -B studio/release.py audit
python3 -B studio/check_overlay.py
python3 -B studio/backup.py
~~~

改画面时可仅重画指定镜头，例如 `python3 -B studio/release.py render --shots 6`。再合成、复核整片与备份。改声音要先按新录次更新分句时间、字幕和章节，重画时间发生变化的镜头。归档包含原录次、19 镜独立 WAV、100 个可连续拼回原轨的逐句 WAV、镜头片段和离线重建脚本。归档中在 `episodes/ep013-fx6-s1.9` 运行 `python3 -B ../pipeline/voice.py`、`python3 -B studio/release.py mux` 和 `python3 -B studio/release.py audit` 即可恢复并检查。

## 文章要同步的内容

更新 pcx-033：开头改用气瓶和空调；互动图加温度滑块，让读者把平台调到消失；补法拉第、安德鲁斯和卡耶泰的历史与一张插画；临界点推导、等面积计算和液相占比算例留在文章；加一道由临界常数求 a、b 的考题。

考题：氮气临界温度 126.2 K、临界压力 3.398 MPa，求 a、b，并判断 298 K 时能否加压液化。答案：a ≈ 0.137 Pa·m⁶/mol²，b ≈ 3.86 × 10⁻⁵ m³/mol；不能。

## 数值来源

| 数值 | 来源 |
| --- | --- |
| 氮气 126.19 K，3.398 MPa | [NIST](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7727379&Mask=57) |
| 氧气 154.58 K | [NIST](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7782447&Mask=45) |
| R32 临界温度 78.1 °C，45 °C 饱和压力 27.9 bar | [Climalife](https://climalife.com/wp-content/uploads/2022/09/uploadsproductmediadocumenthfc-r-32-en.pdf) |

110 K 氮气的平台，范德华模型为 1.91 MPa，按 NIST 的公式算约 1.49 MPa，旁白因此不报这个数。气瓶 200 个大气压和冷凝温度 45 °C 是设定值。已对照第六版上册印刷页 P052–P057，PDF 第 75–80 页。
