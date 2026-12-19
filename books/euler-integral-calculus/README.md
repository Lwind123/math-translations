# 欧拉《积分学原理》卷一（中译本）

- 原书：*Institutionum Calculi Integralis*, Volumen Primum
  （副题意为：自最初原理起，至一阶微分方程的积分，系统讲授积分法）
- 作者：莱昂哈德·欧拉（Leonhard Euler）
- 底本：第三版（Editio tertia），圣彼得堡（Petropoli），
  帝国科学院（Academia Imperialis Scientiarum）印行，1824 年。
  拉丁原文，公有领域；直接译自拉丁原文，不转译任何现代英译本。
  底本扫描与 OCR 文本在 `source/`（vol1.pdf / vol1.txt / vol1_djvu.txt）。
- 翻译状态：卷一全卷译完（§1–705，含勘误表）
- 习题解答：无（原书无习题）
- 勘误：有（`errata/errata-zh.md`、`errata/errata-en.md`，中英双份）

## 进度

| 部分 | 原书页 | 条目 | 状态 |
|---|---|---|---|
| 积分学通论预备知识（Praenotanda）+ 全书总览（Conspectus） | p.1–16 | §1–39 | 已译（`translation/sections/praenotanda.tex`） |
| 第一部分·第一节·第一章 有理微分式的积分 | p.19–47 | §40–87 | 已译 §40–73（理论部分）；§74–87 例题待译（`translation/sections/part1-ch01.tex`） |
| 其余各章（无理微分式、级数、对数与指数式、含角的式、……） | p.48 起 | §88 起 | 未开始 |
| 卷二、卷三 | — | — | 未开始（另建工程） |

记号照录欧拉原式：微分号作 ∂（即今之 d），平方常作 xx、aa，
l 为双曲（自然）对数，Arc. tang. 为反正切。术语译名见 `glossary.md`，
同一术语全书只用一个译名。

## 工程结构

```text
euler-integral-calculus/
  source/        # 底本 PDF 与 OCR 文本
  translation/   # LaTeX 源码与编译好的 PDF
    main.tex             # 主文件：封面/目录/正文片段/参考文献/名词索引
    coverpage.tex        # 封面与说明页（底本、阶段译本、AJbook 署名）
    sections/            # 逐章译文片段（praenotanda.tex、part1-ch01.tex、……）
    references.bib
    AJbook.cls 等        # AJbook 模板文件（见下「署名」）
  errata/        # 勘误表（中英双份，索引到原书页码与条目号）
  glossary.md    # 全书术语表（拉丁—中文）
```

`main.tex` 用 `\IfFileExists` 收入 `sections/` 下的正式片段；
片段尚不存在时自动排占位章，便于先验证工程可编译。

## 排版

- 文档类：AJbook（李文威《代数学方法》卷一模板），版面 A4。
- 正文字号：四号 14 pt。AJbook 硬编码 10 pt 基础类，故在 `main.tex`
  中整体重定义字号阶梯（正文 14 pt、行距 stretch 1.2，
  实际基线距 20.4 pt；小字 12 pt、脚注 11 pt 等按比例放大）。
- 图：彩色 TikZ（深蓝曲线、浅蓝填充、橙色强调、绿/红/紫辅助，
  配色定义在 `main.tex`，取自已验收的颜色样板），图内标注用中文。
- 阶段译本开启 `draftmark`，页脚显示未定稿日期；定稿时改 `false`。

## 编译

TinyTeX 环境（PATH 与说明见 `~/workspace/tools/latex-env/README.md`）：

```bash
export PATH=$HOME/workspace/tools/TinyTeX/bin/x86_64-linux:$PATH
cd translation
xelatex -shell-escape -interaction=nonstopmode main.tex
biber main
xelatex -shell-escape -interaction=nonstopmode main.tex
xelatex -shell-escape -interaction=nonstopmode main.tex
```

`-shell-escape` 供 imakeidx 调用 texindy 生成名词索引
（中文条目须带拼音排序键，如 `\index{jifen@积分}`）。
AJbook 依赖的宏包（tcolorbox、pdfpages、emptypage、setspace、paralist、
isodate、ntheorem、xstring、tikzfill、pdfcol、substr、tex-gyre 等）
已装入本机 TinyTeX；换机编译时缺包用 `tlmgr install <包名>` 补齐。

## 署名（AJbook 模板）

本译本使用李文威《代数学方法》卷一的 AJbook 文档类及配套设置档
（`AJbook.cls`、`font-setup-open.tex`、`titles-setup.tex`、
`mycommand.sty`、`myarrows.sty`）排版，源出
<https://github.com/wenweili/AlJabr-1>，依知识共享署名 4.0 国际
许可协议（CC BY 4.0，<http://creativecommons.org/licenses/by/4.0/>）
使用并在此署名：Copyright 2018 李文威 (Wen-Wei Li)。
本工程对模板的改动：封面重写为本书封面（`coverpage.tex`）、
版面改为 A4、正文字号放大至四号 14 pt、图改用彩色 TikZ、
`main.tex` 中以 Bold 替代本机缺失的 Noto Sans CJK SC Black/Medium
字重；模板文件本身未改动。模板的其余权利与许可条款以原仓库
LICENSE 为准。

欧拉原文已进入公有领域；本中译文仅供个人学习交流。
