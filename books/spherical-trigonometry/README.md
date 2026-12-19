# 球面三角（中文全译本）

- 原书：Isaac Todhunter, *Spherical Trigonometry: For the Use of Colleges and Schools. With Numerous Examples*
- 版本：第五版，London: Macmillan and Co., 1886（剑桥大学出版社印）
- 底本：Project Gutenberg #19770（TeX 源码编码文本，`19770-t.tex`，由 Cornell University Digital Collections 扫描图经 Online Distributed Proofreading Team 校对制作）。原书作者 1884 年逝世，原作已进入公有领域；Project Gutenberg 电子版按其许可证使用，译本说明中保留署名与来源。
- 译本规模：前言（1859 年版前言及 1871 年第三版增补说明）+ 全部 16 章 + 各章习题（EXAMPLES / MISCELLANEOUS EXAMPLES）+ 第十六章数值例题与结果。原书无单独索引与答案册；译本另做自动索引（imakeidx + texindy，中文条目带拼音排序键）。
- 公式：原书公式多无编号，译本按章编号（`\numberwithin{equation}{chapter}`），并在译本说明中注明。
- 图：原书 39 幅图，译本以 TikZ 重绘主要球面三角形/大圆示意图，其余在源码注释标明原图位置并以文字说明图意，不留空白占位。

## 章节清单

| 章 | 中文标题 | 原书标题 | 状态 |
| --- | --- | --- | --- |
| 前言 | 前言 | Preface | 已译 |
| I | 大圆与小圆 | Great and Small Circles | 已译 |
| II | 球面三角形 | Spherical Triangles | 已译 |
| III | 球面几何 | Spherical Geometry | 已译 |
| IV | 边与角的三角函数关系 | Relations between the Trigonometrical Functions of the Sides and Angles of a Spherical Triangle | 已译 |
| V | 直角三角形解法 | Solution of Right-angled Triangles | 已译 |
| VI | 斜三角形解法 | Solution of Oblique-angled Triangles | 已译 |
| VII | 外接圆与内切圆 | Circumscribed and Inscribed Circles | 已译 |
| VIII | 球面三角形面积与球面角盈 | Area of a Spherical Triangle. Spherical Excess | 已译 |
| IX | 近似公式 | On certain approximate Formulae | 已译 |
| X | 大地测量 | Geodetical Operations | 已译 |
| XI | 球面三角形各部分的微小变化 | On small variations in the parts of a Spherical Triangle | 已译 |
| XII | 平面三角与球面三角公式的联系 | On the connexion of Formulae in Plane and Spherical Trigonometry | 已译 |
| XIII | 多面体 | Polyhedrons | 已译 |
| XIV | 向球面定点所作的弧 | Arcs drawn to fixed points on the Surface of a Sphere | 已译 |
| XV | 杂题 | Miscellaneous Propositions | 已译 |
| XVI | 球面三角形的数值解法 | Numerical Solution of Spherical Triangles | 已译 |
| 附 | 索引（译本自动生成） | —（原书无索引） | 已生成 |

## 目录

- `translation/` 翻译源码（LaTeX，ctexbook；`main.tex` + `sections/` 分章）
- `exercises/` 习题说明（习题随章译出，此目录保留 .gitkeep）
- `errata/` 勘误表（中英双份）
- `glossary.md` 全书术语表
- `source/` 底本 TeX（本地对照，不推送大文件时可忽略）

## 构建

```bash
export PATH=$HOME/workspace/tools/TinyTeX/bin/x86_64-linux:$PATH
cd translation
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex
texindy main.idx
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex
```

成品 PDF：`~/workspace/your_files/球面三角-全译本.pdf`（只留整合本）。
