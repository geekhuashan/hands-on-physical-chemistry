# 第十三集　两百个大气压压不出液态空气，空调凭什么？

改版 v2，19 镜，无声片约 4 分 04 秒。2026-12-29 经 eric 看过并认可，是后续各集的[模板](../DIRECTION.md)。**配音还没做，成片未发布。** v1.0.0 仍保存在私有归档。

| 文件 | 内容 |
| --- | --- |
| [script.tsv](studio/script.tsv) | 逐镜旁白和画面，配音以此为准 |
| [cut.py](studio/cut.py) | 19 镜动画。字幕分句写在 `SHOTS16`，动画按句序触发 |
| [art.py](studio/art.py)、[model.py](studio/model.py) | 第一版的绘图零件和范德华氮气模型 |
| [production.json](studio/production.json) | 标题、封面字、章节。章节名待与正文一起定稿 |
| [beats-silent.json](timeline/beats-silent.json) | 无声片时间线，按字数估算 |

## 重画

需要 Python、numpy、pycairo、ffmpeg 和 Noto CJK 字体。在本目录运行，结果写到 `renders/v2/`。

~~~sh
python3 -B studio/cut.py list             # 时间线
python3 -B studio/cut.py stills 20,55,95  # 每镜三张静帧
python3 -B studio/cut.py shot 8 12        # 只渲染第 8、12 镜，无声
~~~

配音后，把实际起止时间写成与 `beats-silent.json` 相同的结构，用 `EP13_BEATS=文件路径 EP13_FINAL=1` 重画。`EP13_FINAL` 会去掉右上角“无声校读版”。`start` 单位为秒，`frames` 为该镜帧数，`cues` 为镜内的起、止秒数和文字。只能改时间，分句数量、顺序和文字不能变。

## 配音时留意

- 片尾第 19 镜要加上“旁白采用花衫本人授权的 AI 复刻音色”，现在还没有。
- 第 2、5、6、11 镜的停顿是给观众看和猜的，别被自动裁剪压掉。
- 重录时间变化较大时，重看第 8、11、13 镜，这三镜的动作跟句子贴得最紧。

## 文章要同步的内容

更新 pcx-033：开头改用气瓶和空调；互动图加温度滑块，让读者把平台调到消失；补法拉第、安德鲁斯和卡耶泰的历史与一张插画；临界点推导、等面积计算和液相占比算例留在文章；加一道由临界常数求 a、b 的考题。

考题：氮气临界温度 126.2 K、临界压力 3.398 MPa，求 a、b，并判断 298 K 时能否加压液化。答案：a ≈ 0.137 Pa·m⁶/mol²，b ≈ 3.86 × 10⁻⁵ m³/mol；不能。

## 数值来源

| 数值 | 来源 |
| --- | --- |
| 氮气 126.19 K，3.398 MPa | [NIST](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7727379&Mask=57) |
| 氧气 154.58 K | [NIST](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7782447&Mask=45) |
| R32 临界温度 78.1 °C，45 °C 饱和压力 27.9 bar | [Climalife](https://climalife.com/wp-content/uploads/2022/09/uploadsproductmediadocumenthfc-r-32-en.pdf) |

110 K 氮气的平台，范德华模型为 1.91 MPa，按 NIST 的公式算约 1.49 MPa，旁白因此不报这个数。气瓶 200 个大气压和冷凝温度 45 °C 是设定值。教材节号和页码沿用旧版记录，制作前请对照原书 P052–P057 核一遍。
