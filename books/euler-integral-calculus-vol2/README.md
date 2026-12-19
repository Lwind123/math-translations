# 欧拉《积分学原理》卷二（中译本）

- 原书：*Institutionum Calculi Integralis*, Volumen Secundum
  （副题意为：论如何由二阶及更高阶微分的既定关系，求单变量函数）
- 作者：莱昂哈德·欧拉（Leonhard Euler）
- 底本：第二版（Editio altera et correctior），圣彼得堡（Petropoli），
  帝国科学院印行，1792 年。拉丁原文，公有领域
  （archive.org `bub_gb_JcMWArCkEnUC`，466 页扫描）；
  直接译自拉丁原文，不转译 Ian Bruce 或任何现代英译本。
- 翻译状态：卷二全卷（第一节第一至十二章、第二节第一至五章，
  条目 §706–§1275，原书 p.3–434）
- 习题解答：无（原书无习题）
- 勘误：有（`errata/errata-zh.md`、`errata/errata-en.md`）；
  原书疑似误印在译文中照录并加译注，不默改。

记号照录欧拉原式：微分号作 ∂（即今之 d），二阶微分 ∂∂y，
平方常作 xx、aa，l 为双曲（自然）对数，sin./cos./Ang. tang. 照录。
术语译名见 `glossary.md`（沿用卷一术语表）。

## 工程结构

```text
euler-integral-calculus-vol2/
  source/        # 底本 PDF（vol2.pdf）
  translation/   # LaTeX 源码
    main.tex / coverpage.tex / references.bib
    sections/    # part2s1-ch01..12.tex、part2s2-ch01..05.tex
    AJbook.cls 等  # AJbook 模板文件（见署名）
  errata/        # 勘误表（中英双份）
  glossary.md    # 术语表
```

## 排版与署名

- 文档类：AJbook（李文威《代数学方法》模板，源出
  https://github.com/wenweili/AlJabr-1 ，CC BY 4.0，
  Copyright 李文威 (Wen-Wei Li)），版面 A4。
- 正文字号四号 14 pt（main.tex 重定义字号阶梯，行距 stretch 1.2）。
- 图：彩色 TikZ，中文标注；无原图处为译者示意图并注明。

## 编译

```bash
export PATH=$HOME/workspace/tools/TinyTeX/bin/x86_64-linux:$PATH
cd translation
xelatex -shell-escape -interaction=nonstopmode main.tex
biber main
xelatex -shell-escape -interaction=nonstopmode main.tex
xelatex -shell-escape -interaction=nonstopmode main.tex
```
