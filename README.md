# 数学教材翻译

个人学习用的数学专业书籍中文翻译、习题解答与勘误仓库。

## 目录结构

每本书一个文件夹，放在 `books/` 下：

```text
books/<书名>/
  translation/   # 翻译源码（LaTeX）与编译好的 PDF
  exercises/     # 课后习题解答源码与 PDF
  errata/        # 勘误表（中英双份，索引到原书页码）
  glossary.md    # 全书术语表
```

## 翻译流程

1. 原书 PDF 转 Markdown/LaTeX 初稿
2. 先建全书术语表，同一术语全书只用一个译名
3. 逐章翻译，公式、编号、交叉引用与原书一一对应
4. XeLaTeX 完整构建：xelatex → xelatex → biber → xelatex → xelatex
5. 三重校验：编译无错误、术语一致性、对照原书抽查公式与编号
6. 发现原书错误记入勘误表，不在译文里默默改动

## 已完成译本

- `books/discrete-mathematics-open-introduction/` Oscar Levin《离散数学：开放导论》第4版（CC BY-NC-SA 4.0）
- `books/spherical-trigonometry/` Isaac Todhunter《球面三角》（Project Gutenberg #19770，公版）
- `books/calculus-made-easy/` Silvanus P. Thompson《微积分原来这么简单》（Project Gutenberg #33283，公版）
- `books/euler-integral-calculus/` 欧拉《积分学原理》卷一全译本（拉丁原文公版，AJbook 排版）
- `books/euler-integral-calculus-vol2/` 欧拉《积分学原理》卷二全译本（拉丁原文公版，AJbook 排版）
- `books/euler-integral-calculus-vol3/` 欧拉《积分学原理》卷三全译本（拉丁原文公版，AJbook 排版，含变分法附录与补遗）
- `books/hardy-course-of-pure-mathematics/` 哈代《纯数学教程》全译本 + 习题解答（Project Gutenberg #38769，1921 年第 3 版公版，AJbook 排版，彩色 TikZ 图）

译本 PDF 为二进制文件，无法经连接器 snapshot 推送；源码在此仓库，PDF 需手动上传到各书 `translation/` 目录（离散数学译本 PDF 已手动上传）。

## 说明

译作仅供个人学习交流。原书版权归原作者与出版社所有；如涉及侵权，请联系删除。
