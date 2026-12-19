# 欧拉《积分学原理》卷三（中译本）

- 原书：*Institutionum Calculi Integralis*, Volumen Tertium
  （副题意为：论如何由任意阶微分的既定关系，求两个及更多变量的函数；
  附变分法附录与补遗）
- 作者：莱昂哈德·欧拉（Leonhard Euler）
- 底本：圣彼得堡帝国科学院印行，1770 年。拉丁原文，公有领域
  （archive.org `bub_gb_TswySyE_emoC`，673 页扫描）；
  直接译自拉丁原文，不转译 Ian Bruce 或任何现代英译本。
- 翻译状态：卷三全卷（第一部分二元函数三节共十四章、
  第二部分三元函数四章、变分法附录七章、补遗；条目自 §1 重新起，
  原书 p.3–639）
- 习题解答：无（原书无习题）
- 勘误：有（`errata/`）；原书疑似误印照录并加译注，不默改。

记号照录欧拉原式：本卷微分多作 dx、dy、dz，偏微分之比作
(∂z/∂x) 式括弧记号，平方常作 xx，l 为双曲（自然）对数。
术语译名见 `glossary.md`（沿用卷一、卷二术语表）。

## 排版与署名

AJbook（李文威《代数学方法》模板，wenweili/AlJabr-1，CC BY 4.0，
Copyright 李文威），A4，正文四号 14 pt，彩色 TikZ 图中文标注。

## 编译

```bash
export PATH=$HOME/workspace/tools/TinyTeX/bin/x86_64-linux:$PATH
cd translation
xelatex -shell-escape -interaction=nonstopmode main.tex
biber main
xelatex -shell-escape -interaction=nonstopmode main.tex
xelatex -shell-escape -interaction=nonstopmode main.tex
```
