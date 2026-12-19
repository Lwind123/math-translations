# 微积分原来这么简单（Calculus Made Easy）中文全译本

- 原书：*Calculus Made Easy: Being a very-simplest introduction to those beautiful methods of reckoning which are generally called by the terrifying names of the Differential Calculus and the Integral Calculus*
- 作者：Silvanus P. Thompson（西尔瓦努斯·P·汤普森，1851–1916），原书署名仅作 “F.R.S.”（皇家学会会员）
- 版本：1910 年初版；1914 年第二版（增订版），Macmillan and Co., Limited，伦敦
- 底本：Project Gutenberg 电子书 #33283（第二版），https://www.gutenberg.org/ebooks/33283 ，HTML+SVG 版（公式带 TeX 标记），2026-12-19 获取
- 版权：原书在美国为公版（Public domain in the USA）；作者卒于 1916 年。Project Gutenberg 商标与许可说明见其官网，本译本仅作署名致谢，不冒用其商标。
- 翻译状态：已完成整本翻译——第二版序言、序幕（Prologue）、第 I–XXI 章、尾声与寓言（Epilogue and Apologue）、标准形式表、全部习题及书末答案、书末出版商数学书目选录；原书无索引，译本另编自动索引（拼音排序）。
- 习题解答：原书习题随各章译出，书末答案整表译出（见 `translation/sections/answers.tex`）；`exercises/` 目录保留占位。
- 勘误：有，见 `errata/errata-zh.md` 与 `errata/errata-en.md`。原书（及古登堡转录）错误不默默改译文：正文给出正确形式并以脚注/勘误表登记。
- 术语：见 `glossary.md`，全程统一。原书以 $\epsilon$ 记自然对数的底，译本保留。
- 排版：ctexbook，四号（约14pt；本机 ctex 的 zihao 不接受 4，以等效字号设置实现），行距 1.2，A4，边距 2.1cm；图表以 TikZ 重绘示意图。
- 成品 PDF：`~/workspace/your_files/微积分原来这么简单-全译本.pdf`（只留整合本）。
- 构建：见 `~/workspace/tools/latex-env/README.md`；在 `translation/` 下依次运行 xelatex、xelatex、xelatex、texindy main.idx、xelatex、xelatex（无参考文献，不需 biber）。
- 署名：原著 Silvanus P. Thompson；中文翻译与 LaTeX 重排由 Muse（奶龙）完成，2026 年 12 月。
