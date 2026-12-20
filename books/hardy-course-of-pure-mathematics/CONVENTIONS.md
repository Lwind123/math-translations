# Hardy《纯数学教程》翻译与习题解答规范（所有分块代理必读）

底本：source/chapters/*.tex（Gutenberg #38769 LaTeX 源码按章切分）。
你的分块源文件在 source/chunks/ 下，文件名如 ch04-03.tex。
产出两份文件：
- 译文：translation/sections/chunks/<同名>.tex
- 习题解答：exercises/sections/chunks/<同名>.tex（本块无习题则写一行注释）

## 译文格式
- 章首（仅每章第一块）：`\chapter{中文标题}`，标题对照表见下。
- 原书小节 `\Paragraph{n. Title.}` → `\hpar{n}{中文标题}`，正文紧跟。
- 定理/定义/推论：用 `\begin{theorem}...\end{theorem}`、`\begin{definition}`、`\begin{corollary}`；
  原书 Theorem 后带小节号（如 Theorem 12）时在正文首句注明「（原书定理 12）」类字样或直接保留编号文字。
- 习题组 `\begin{Examples}{XX.}` → `\exgroup{XX}`，随后用 enumerate 或逐题 `\textbf{1.}` 排题面，
  题面必须完整译出（解答册靠题号对照）。组内方括号提示照译。
- 公式原样保留数学内容，改成标准 LaTeX：`\[...\]` 或 equation 环境均可；
  原书自定义宏须展开：\tfrac→\frac，\SecNo[§]{n}→§n，\okrickRef{Ch.}{IV}→第 IV 章，
  \Fig{n}→图 n，\PageSep{..} 删除，\Item{n.}→\textbf{n.}，\Loosen 等排版宏删除，
  \emph 保留，\textsc 人名保留英文或译名（见术语表）。
- 图：原书 \Figure[..]{n}{pXXX} → 用彩色 TikZ 重绘示意图（配色 deepblue/softorange/softgreen/softred/softpurple，
  填充 lightblue 等，标注中文），放在 figure 环境中，`\caption{图 n：中文说明}`。
  画不出精确原图的，画结构示意并在 caption 注明「示意图」。
- 脚注照译为 \footnote{}。索引：重要术语首次出现加 \index{pinyin@中文}（拼音小写无空格）。
- 译名统一见 glossary.md；人名 Hardy=哈代，其余外国人名首次出现给中文译名+英文原名括注，
  之后用中文译名；拿不准译名的保留英文原名。
- 信、达、贴合原著、中文语感、无翻译腔；长句拆顺；不增删内容；
  原书疑似错误照译并在文件末尾注释 `% ERRATA: ...` 记录（中英对照）。
- 不要在分块文件里写 \documentclass 或导言区；只写正文片段。
- 英文残留清零（专名、书名、公式内 \text 除外）。

## 习题解答格式
- 每章第一块解答文件以 `\chapter{第 X 章习题解答}` 开头（X 用中文数字+原章号，如「第一章（Chapter I）习题解答」）。
- 每组习题先 `\exgroup{XX}`，逐题 `\solhead{XX}{题号}` 后简述题意（一两句）再完整求解：
  关键步骤、所用定理名称、必要验算，过程清晰完整，不是只给答案。
- 简单计算题也要写出关键变形；证明题写完整逻辑链；难题先给思路一句再求解。
- 原书题面自带答案/提示的，核对一致；不一致在该题末尾注明并加 `% ERRATA:` 注释。
- 可用 SymPy 验算（python3 -c "import sympy; ..." 若可用）。
- 解答中引用正文定理用「§n」或定理名，不用未定义的 \ref。

## 章标题对照
I 实变量；II 实变量函数；III 复数；IV 正整数变量的函数的极限；
V 连续变量的函数的极限；VI 导数与积分；VII 微积分的补充定理；
VIII 无穷级数的收敛性等；IX 对数函数与指数函数；
X 对数、指数与圆函数的一般理论。附录 I--IV 标题照译。

## 质量
写完自查：题数与源块 \Item 计数一致；公式括号配平；无未展开的原书宏
（grep '\\Paragraph\\|\\Item\\|\\Figure\\|\\PageSep\\|\\okrickRef\\|\\SecNo' 应无结果，注释除外）。
