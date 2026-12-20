# Hardy《纯数学教程》（中译本 + 习题解答）

- 原书：G. H. Hardy, *A Course of Pure Mathematics*（《纯数学教程》）
- 作者：G. H. 哈代（G. H. Hardy）
- 底本：第三版（剑桥大学出版社，1921），Project Gutenberg #38769
  （美国公有领域）及其 LaTeX 源码版
  <https://www.gutenberg.org/ebooks/38769>。只译这一公版底本。
- 内容：三版序言与一、二版序言摘录、十章正文、四篇附录；
  原书小节 § 编号与习题罗马数字分组（Examples I–XCVIII 及各章杂题）
  全部保留，以便与原书对照。
- 习题解答：全书习题逐题完整求解，单独成册（`exercises/`），
  每题简述题意并标注习题组与题号，关键步骤、所用定理与必要验算齐全。
- 勘误：`errata/errata-zh.md`、`errata/errata-en.md`（中英双份）。
  翻译与解题中发现的原书疑似错误、记号不一致与条件缺失记入勘误，
  译文原则上照原书保留，明显排印错误改正者亦在勘误中说明。
- 术语：`glossary.md`，同一术语全书只用一个译名。

## 工程结构

```text
hardy-course-of-pure-mathematics/
  source/        # 底本 LaTeX 源码与分块（不入库，见仓库 .gitignore）
  translation/   # 全译本 LaTeX 源码
    main.tex             # 主文件
    coverpage.tex        # 封面与说明页（底本、许可、AJbook 署名）
    sections/chunks/     # 分块译文（61 块，编辑对象）
    sections/*.tex       # assemble.py 拼装的章文件（勿直接编辑）
    AJbook.cls 等        # AJbook 模板文件（见下「署名」）
  exercises/     # 习题解答册，结构同 translation/
  errata/        # 勘误表（中英双份）
  glossary.md    # 全书术语表
  CONVENTIONS.md # 分块翻译/解题约定
  assemble.py    # 由分块拼装章文件
  collect_errata.py  # 收集分块中的 % ERRATA: 注释生成勘误表
```

## 排版

- 文档类：李文威 AJbook（《代数学方法》卷一模板），版面 A4，
  版心左右边距 1.9 cm。
- 正文字号约 16 pt（三号量级），行距 stretch 1.25；
  数学字号略小（14.5 pt）以减少长公式溢出。习题解答册同规格。
- 图：彩色 TikZ 重绘（深蓝曲线、浅蓝填充、橙色强调、绿/红/紫辅助），
  图内标注汉化，图题注明「示意图」。
- 目录可点击，PDF 书签齐全；书末名词索引按汉语拼音排序。

## 编译

TinyTeX 环境（PATH 与说明见 `~/workspace/tools/latex-env/README.md`）：

```bash
export PATH=$HOME/workspace/tools/TinyTeX/bin/x86_64-linux:$PATH
python3 assemble.py
cd translation   # 或 exercises
xelatex -shell-escape -interaction=nonstopmode main.tex
xelatex -shell-escape -interaction=nonstopmode main.tex
xelatex -shell-escape -interaction=nonstopmode main.tex
```

`-shell-escape` 供 imakeidx 调用 texindy 生成名词索引
（中文条目带拼音排序键，如 `\index{jixian@极限}`）。
AJbook 依赖的宏包已装入本机 TinyTeX；换机编译缺包用
`tlmgr install <包名>` 补齐。

## 署名（AJbook 模板）

本译本使用李文威《代数学方法》卷一的 AJbook 文档类及配套设置档
（`AJbook.cls`、`font-setup-open.tex`、`titles-setup.tex`、
`mycommand.sty`、`myarrows.sty`）排版，源出
<https://github.com/wenweili/AlJabr-1>，依知识共享署名 4.0 国际
许可协议（CC BY 4.0，<http://creativecommons.org/licenses/by/4.0/>）
使用并在此署名：Copyright 李文威 (Wen-Wei Li)。
本工程改动：封面重写、版面 A4、正文字号放大至约 16 pt、
版心放宽、图改用彩色 TikZ；模板文件本身未改动。

## 说明

本译本为快速并行逐章翻译加公式与习题抽查复核，非逐字精校定本；
图中多为示意图重绘。引用时请以英文原著为准。
哈代原文已进入公有领域；本中译文与习题解答仅供个人学习交流。
