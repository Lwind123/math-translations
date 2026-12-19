# 离散数学：开放导论（中文译本）

- 原书：Oscar Levin, *Discrete Mathematics: An Open Introduction*, 4th Edition
- 官网：https://discrete.openmathbooks.org/dmoi4.html
- 源码：https://github.com/oscarlevin/discrete-book
- 许可证：CC BY-NC-SA 4.0（署名-非商业-相同方式共享）。本译本为演绎作品，
  同样以 CC BY-NC-SA 4.0 发布。许可全文：https://creativecommons.org/licenses/by-nc-sa/4.0/
- 原书规模：549 页 PDF；正文 0–6 章，附录含提示、解答、符号表与索引。

## 章节清单与进度

| 章 | 标题 | 原书页 | 状态 |
| --- | --- | --- | --- |
| 前言 | 致谢 / 前言 / 如何使用本书 | vii–xii | 已译 |
| 0 | 引论与预备知识 | 1–12 | 已译 |
| 1 | 逻辑与证明 | 13–98 | 已译 |
| 2 | 图论 | 99–190 | 已译 |
| 3 | 计数 | 191–310 | 已译 |
| 4 | 数列 | 311–388 | 已译 |
| 5 | 离散结构再探 | 389–420 | 已译 |
| 6 | 附加专题（生成函数、数论） | 421–448 | 已译 |
| 附录 | 符号表（提示/解答随题译出，索引自动生成） | 449–549 | 已译 |

## 目录

- `translation/` 翻译源码（LaTeX，ctexbook）与参考文献
- `exercises/` 习题解答（后续阶段）
- `errata/` 勘误表（中英双份）
- `glossary.md` 全书术语表
- `source/` 原书 PDF（不推送，仅本地对照）
- `translation/assets/images/qrcode.png` 前言二维码图片，来自原书官方源码仓库
  oscarlevin/discrete-book 的 `assets/images/qrcode.png`，指向
  https://discrete.openmathbooks.org/ 。该 PNG 为二进制文件，未随文本 snapshot
  推送到本仓库；本地构建时放在上述路径即可，缺失时可从官方源码仓库重新下载。

## 构建

```bash
export PATH=$HOME/workspace/tools/TinyTeX/bin/x86_64-linux:$PATH
cd translation
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex
biber main
xelatex -interaction=nonstopmode main.tex
texindy main.idx
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex
```
