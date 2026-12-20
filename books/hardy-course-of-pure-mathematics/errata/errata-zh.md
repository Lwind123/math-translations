# Hardy《纯数学教程》勘误表（中文）

底本：G. H. Hardy, *A Course of Pure Mathematics*, 3rd ed. 1921，Project Gutenberg #38769。以下为翻译与习题解答过程中发现的原书疑似错误、记号不一致、条件缺失与转录问题；译文原则上照原书保留并在此注明，个别明显排印错误在译文中改正者亦在此说明。条目按分块（章-块）顺序排列，`translation` 为译文册发现，`exercises` 为习题解答册发现。

共 380 条。

## ch01-02（exercises）

1. §9 中 -alpha 的构造对有理数 alpha 给出的是端点落在下类的分割，与 §7「下类无最大成员」的约定不一致；须按 §7 约定取代表元后，0=-0 才按 §9(i) 成立。英文原文：putting all numbers -A in the lower class and all numbers -a in the upper.

## ch01-03（translation）

2. 习题 VI 第 3 题原文未注明 $\alpha\ne 0$；倒数 $1/\alpha$ 仅在 $\alpha\ne 0$ 时有定义。
3. 习题 VII 第 2 题原文作 "tangents at the ends of the diameters"，直径 $PQ$ 只有一条，译文按单数理解。
4. 习题 VII 第 4 题第二式原文未注明符号条件；实数范围内须 $p\ge 0$、$q\ge 0$，一般情形为 $\sqrt{p^{2}q}=|p|\sqrt{q}$。
5. §14 原文 $\sqrt{MN}$ 处有排版变体标记，译文取 $\sqrt{MN}$。
6. 习题 VIII 第 2、3 题原文未明说被开方数为正（第 2 题须 $a>0$，第 3 题须 $a,b\ge 0$），实数范围内应作此理解。

## ch01-04a（translation）

7. 第一章杂题第 2 题末尾条件 $0<a_k<k$ 字面上对 $k=1$ 不可能成立（此时无整数 $a_1$ 满足 $0<a_1<1$），正整数将无此种表示；须理解为该条件适用于 $k\geq 2$，而 $k=1$ 时 $a_1$ 为正整数。原文 "0 < a_k < k" 未作此区分。解答册中已按此理解处理并注明。

## ch01-04a（exercises）

8. 第一章杂题第 2 题题面末尾条件 $0<a_k<k$ 字面上排除了 $k=1$，正整数无此种表示；本解答按“该条件适用于 $k\geq 2$，$k=1$ 时 $a_1$ 为正整数”理解，存在性与唯一性在此理解下成立。

## ch01-04b（translation）

9. Ex.3 uniqueness as printed fails (e.g. 3/2=[1;2]=[1;1,1]); need last partial quotient >1 when n>1. 第3题唯一性须加末项>1（n>1）的约定。
10. Ex.10 identity as printed has sum a_s^2 for sum b_s^2, and the last sum must be over r<s (or carry factor 1/2 over all r,s). 第10题恒等式右端第二个因子应为 sum b_s^2，末项求和应限于 r<s。
11. Ex.14 hint as printed ("express sqrt(p) as M+N sqrt(q)") cannot hold for dissimilar surds; proof proceeds by grouping terms instead. 第14题提示按字面与不同类根式矛盾，解答改用分组法。
12. Ex.19 needs existence of solutions and "all values" read as all (complex) algebraic solutions; with real solutions only, or no solutions, the claim can fail. 第19题须假定解存在且“所有值”指全部代数（复）解。
13. Ex.21 first value 2m assumes m>0; in general it is 2|m|. 第21题第一个值 2m 假定 m>0，一般应为 2|m|。
14. Ex.24 bracketed generalisation is false as stated (m=4, p=4: -2+(p^{1/4})^2=0); "p not a perfect m-th power" is insufficient. 第24题方括号中的一般断言不成立，条件不足。
15. Ex.25, 26 implicitly assume A,B,C,D rational. 第25、26题隐含 A,B,C,D 为有理数。
16. Ex.28 coefficient 9b^3+a should be 8b^3+a (and a,b rational); as printed it is false, e.g. a=4,b=1. 第28题系数应为 8b^3+a，且 a,b 应为有理数。
17. Ex.29 hint prints a for alpha in the expansions of x^2,...,x^n; the determinant argument also needs a degenerate-case supplement. 第29题提示中 a 应为 alpha，行列式论证还须补退化情形。
18. Ex.34 needs the polynomial not identically zero (e.g. a_0 nonzero); otherwise x is unrestricted. 第34题须假定多项式不恒为零。

## ch01-04b（exercises）

19. Ex.3 uniqueness needs last partial quotient >1 when n>1; counterexample 3/2=[1;2]=[1;1,1].
20. Ex.10 identity as printed: sum a_s^2 should be sum b_s^2; last sum over r<s.
21. Ex.14 printed hint cannot hold literally for dissimilar surds; grouping proof used instead.
22. Ex.19 needs existence of solutions and all (complex) solutions rational.
23. Ex.21 value 2m assumes m>0; generally 2|m|.
24. Ex.24 bracketed generalisation false as stated (m=4,p=4).
25. Ex.28 coefficient 9b^3+a should be 8b^3+a; a,b rational assumed.
26. Ex.29 hint prints a for alpha; degenerate case needs supplement.
27. Ex.34 needs polynomial not identically zero.

## ch02-01（translation）

28. §23 中 x 取值表最后一项源文件作 3，与 y=9 及前后对称的取值序列不合，应为 -3；译文已改正为 -3。(Source table in §23 lists last x as 3; it should be -3.)

## ch02-01（exercises）

29. 习题 X 第 6 题原书称最大素因子对“整数值”有定义，严格说 0、±1 无素因子，应限于 |x|>=2 的整数；解答中已注明。

## ch02-02（translation）

30. XV.4 原书作 between 2cos((p-q)x/2) and -2cos((p+q)x/2)；由和差化积，包络应为 ±2cos((p-q)x/2)，第二个 (p+q) 疑为 (p-q) 之误。译文照原书译，解答中按更正后命题证明并说明。
31. XV.6 提示中 y=0 时 x=1/(mπ) 须 m≠0（m 为非零整数），原书未注明。
32. XIV.5 提示 y=√x / y=√(-x) 应理解为二值 ±√x / ±√(-x)，与紧接着的“两个值”一致。

## ch02-02（exercises）

33. XV.4 原书下包络 -2cos((p+q)x/2) 应为 -2cos((p-q)x/2)，解答按更正后命题证明。
34. XV.6 提示中零点 x=1/(mπ) 须 m≠0；XIV.5 提示中 y=√x 应为 ±√x。解答中已注明。

## ch02-03a（translation）

35. 习题 XVI 第 11 题公式，底本源码作 sqrt{(1+p^2)/(1+q^2)}，转录者注指出原书图版作 sqrt{(10+p^2)/(10+q^2)}；译文照源码公式，论证对任一正常数代替 1 均成立。
36. 习题 XVII 第 1 题半径原书作 {sqrt{b^2-ac}}/a；当 a<0 时半径应为 sqrt{b^2-ac}/|a|，译文照原书。

## ch02-03a（exercises）

37. 同译文注：源码公式常数作 1，转录者注指原书图版作 10；以上论证把 1 换成任一正常数均成立。
38. 原书半径作 {sqrt{b^2-ac}}/a，未取绝对值；a<0 时应为 sqrt{b^2-ac}/|a|。
39. 习题 XVI 第 8 题断言对 N=1 不成立：线段 (0,1)--(1,1) 上分母为 1 的点有 (0,1),(1,1) 两点，而小于 1 且与 1 互素的正整数为 0 个；N>1 时断言成立。

## ch02-03b（translation）

40. 第 9 题圆的方程中 x 的系数原文作 (1/8)n^2-(1/2)pn+(1/2)n+q， 代入抛物线后多出 n^2(1-n)x/8 一项；应为 (1/8)n^3-(1/2)pn+(1/2)n+q。
41. 第 19 题公式分母原文作 x+(x-1)sqrt((2-x)/3)，在 x=1/2 处右端为 -sqrt(2)/2，与左端 sqrt(2)/2 不符；应为 x-(x-1)sqrt((2-x)/3)， 即 x+(1-x)sqrt((2-x)/3)，此时公式近似成立。

## ch02-03b（exercises）

42. 原题圆方程 x 的系数 (1/8)n^2 应为 (1/8)n^3。
43. 原题分母 x+(x-1)sqrt((2-x)/3) 应为 x-(x-1)sqrt((2-x)/3)。

## ch03-01（translation）

44. Ex. XX.4 as printed omits the condition alpha+beta+gamma=0; without it the converse is false (any three vectors in a plane are linearly dependent). 习题 XX 第 4 题原题漏了条件 α+β+γ=0；无此条件时 逆命题不成立（平面内任意三个向量都线性相关）。译文照原题译出，解答册中 给出反例并证明修正后的命题。
45. Ex. XX.6 / its hint divide by alpha+beta-1 without comment; if alpha+beta=1 the lines RU and TS are parallel to AC and have no finite intersection with it. 习题 XX 第 6 题及其提示未加说明地除以 α+β-1；当 α+β=1 时 RU 与 TS 都平行于 AC，与 AC 无有限交点。 译文照原题译出，解答册中补上这一情形。

## ch03-01（exercises）

46. Ex. XX.4 as printed omits alpha+beta+gamma=0; the converse is then false. 原题漏了 α+β+γ=0，无此条件逆命题不成立，见上反例。
47. Ex. XX.6 hint divides by alpha+beta-1; the case alpha+beta=1 (RU, TS parallel to AC) is not mentioned. 提示中除以 α+β-1，未提 α+β=1 时两线平行于 AC 的情形。

## ch03-02（translation）

48. §42 原文 "define x+yi as in §§37 and 40"（像 §37 与 §40 中那样定义）： §40 为因式定理，复数的定义在 §39，疑应作 §§37 and 39；译文照原文保留 §40。
49. §43 原文 "satisfied by one value of x only, viz. -b/a" （只被 x 的一个值满足，即 -b/a）：此处变量应为 z，疑为原书笔误；译文照原文保留 x。
50. §44 原文 "z the argument of P" 与下文 amplitude（辐角）并用， argument 在此指表示点 P 的复数 z 本身，与现代 arg z（辐角）含义不同； 译文作“P 的复数表示（原文 argument）”以免与辐角混淆。

## ch03-02（exercises）

51. 本块无编号习题组；§39 例 (1) 原文只说解存在唯一 “unless C coincides with O”，未区分被除数为零时解不唯一的情形， 解答中已补明。§43 (3) 原文未明言重根按重数计，解答中已注明。

## ch03-03a（translation）

52. Ex. XXI.2 原文未排除零复数（其辐角无定义）；译文照译，解答中注明非零情形。
53. Ex. XXI.11 "similar" 实指同向（直接）相似且顶点按所给次序对应；镜像相似需取共轭条件。译文照译，解答中说明。
54. Ex. XXI.12 原文未明说 alpha,beta,gamma 不全为零（否则平凡）；解答中补明。
55. Ex. XXI.14 有实根/纯虚根的消元条件在 B=0（resp. b=0）时只是必要条件，还需判别式条件；译文照译，解答中修正说明。

## ch03-03a（exercises）

56. Ex. XXI.14 原书有实根/纯虚根条件在 B=0（resp. b=0）时仅为必要条件，须另加判别式条件 b^2>=c（resp. B^2+c>=0）；已在解答中补正。
57. Ex. XXI.2 零复数辐角无定义；Ex. XXI.11 相似指同向相似；Ex. XXI.12 须 alpha,beta,gamma 不全为零。均已在解答中注明。

## ch03-03b（translation）

58. 第21题逆变换原书作 Z=(dz-b)/(cz-a)，应为 Z=(b-dz)/(cz-a)=(dz-b)/(a-cz)（符号有误）。
59. 第28题行列式条件须补充 alpha,beta,gamma 两两不同（或至少不全相等且能定出仿射关系）； 否则取三者相等行列式恒为零，条件平凡。译文照原样，解答中按修正版证明。
60. 第31(ii)题 t 取遍实数时漏掉圆上一点 c-rho（对应 t=无穷远）；第31(iv)题 b/c 为实数时 轨迹只是直线上一条射线（c=0 时才是整条直线）。译文照原样，解答中注明。

## ch03-03b（exercises）

61. 第20题 lambda=1 时轨迹为垂直平分线（退化），原书未提。
62. 第21题逆变换符号、 第28题 alpha,beta,gamma 须两两不同、 第31(ii)(iv)题漏点与射线问题，见译文文件末尾勘误，解答中已按修正版处理。

## ch03-04（translation）

63. §48 设 rho>0 即默认 a 非零；a=0 时方程 z^n=a 只有根 0（重根），“恰有 n 个根”须在此理解下成立。原文 "rho is positive" 未明说 a=0 的例外。
64. 杂题 5 提示中先设对应复数为 z_1..z_4，恒等式中却写作 x_1..x_4，记号前后不一致，译文照原样保留。原文 "Let z_1,...,z_4... (x_1-x_4)(x_2-x_3)+..."。
65. 杂题 10 当 a=0 时 am a 无定义，而两根互为相反数的单位模根（如 1 与 -1）满足 |a|<=2、|b|=1 却无法满足第三个条件；原文 "am b = 2 am a" 未排除 a=0。
66. 杂题 13 断言须补充 (a,b) 非零，且“不能含共轭虚点对”只对非实虚直线成立，实直线即为反例；原文 "an imaginary line cannot contain a pair of conjugate imaginary points" 未作此区分。
67. 杂题 16 原文 "except x = 1" 应为 except omega = 1，且 omega 须为本原 n 次单位根：如 n=4、omega=-1 时左端保留 a_2 x^2 项，公式不成立。译文照原样。
68. 杂题 22 c=0、a=d 且 b=0 时变换为恒等变换，处处是不动点，与“除非 a=d 否则一个不动点”的说法须作此例外理解。原文未提此情形。
69. 杂题 27 未注明 c 为实数（且非零）；c 为一般复数时结论不成立。原文 "z = {(Z-ci)/(Z+ci)}^2" 未给 c 的条件。
70. 杂题 29 提示中方程 z^2+2zZ cos omega+Z^2=1 原文以冒号结尾（底本注 [sic]），译文改为句号。
71. 杂题 30 严格说 z=aZ^m+bZ^n（Z 在单位圆上）一般描出的是次摆线型轨迹，只有系数与指数满足特殊比值时才是内摆线或外摆线；原文 "a hypo- or epi-cycloid" 说法过宽。
72. 杂题 32 当 c<1/2 时 pi/c>2pi，所得不是通常意义下的圆月形（像会重叠缠绕），通常圆月形须 c>=1/2 并选定幂的分支；原文只给 0<c<1。

## ch03-04（exercises）

73. XXII 第 2 题须设 $n>1$；$n=1$ 时左端为 $1$，不为 $0$。原书未注明。
74. 杂题第 1 题的等式在退化情形 $x=y=z$（三点重合）也成立；严格说应设三点不全重合，或把重合情形视为退化的等边三角形。
75. 杂题第 3 题须设三个小三角形同定向相似；若定向不一致（$\lambda$ 取共轭等），结论一般不成立。原书未明说。
76. 杂题第 5 题原书提示中恒等式用 $x_1,\dots,x_4$，而前文定义的是 $z_1,\dots,z_4$，系记号不一致（疑为排印错误）；本解答统一用 $z_i$。
77. 杂题第 7 题在退化情形 $z'=0$（$z=\pm1$）或 $z=0$（$z'=\pm1$）时椭圆退化为线段；应设 $z,z'$ 均非零。
78. 杂题第 10 题在 $a=0$ 时 $\arg a$ 无定义；此时两根互为相反数、$|b|=1$ 即可，结论仍成立，题面条件应把 $a=0$ 单列或改述为 $a^{2}/b$ 为非负实数。
79. 杂题第 11 题须设两实根互不相同；若 $p=q$（重实根），三点恒共圆，但所给等式一般不成立。原书未注明。
80. 杂题第 16 题须设 $\omega$ 为本原 $n$ 次单位根；仅设 $\omega\ne1$ 不够（如 $n=4$、$\omega=-1$ 时左端保留全部偶次项）。原书条件缺失。
81. 杂题第 19 题须设变换非退化，即 $b+ac\ne0$；若 $b=-ac$，则 $x\equiv a$ 为常点。原书未注明。
82. 杂题第 21 题中 $t^2<1$ 时 $\sqrt{t^4-t^2}$ 的符号（支）未指定；本解答取 $+i\sqrt{t^2-t^4}$，取另一支则轨迹为下半圆，运动关于实轴镜像。
83. 杂题第 23 题方向易混：线段在 $z$ 平面、半圆在 $Z$ 平面，用的是逆关系 $Z=(1-iz)/(z-i)$，得上半圆；若把 $f(Z)=(1+iZ)/(Z+i)$ 直接作用于线段则得下半圆，循环顺序反向。原书未明说方向。
84. 杂题第 27 题未说明 $c$ 的性质；本解答设 $c$ 为正实数，此时半圆为右半圆盘。$c<0$ 时为左半圆盘，$c$ 非实数时结论须相应修改。
85. 杂题第 29 题须设系数为一般情形（如 $a,b\ne0$、$ab-h^2\ne0$、平移后常数项非零）；退化情形下分支点可能重合或在无穷远，标准形与 $\csc\omega$ 的说法须另行处理。原书未注明。
86. 杂题第 30 题说法不确切：$m,n$ 同号时轨迹为外摆线型旋轮线，且仅当 $|a|m=|b|n$ 时才是带尖点的真正摆线；内摆线对应两指数异号（如 $z=aZ^{m}+b\bar Z^{\,n}$）。原书未注明这些条件。

## ch04-01（translation）

87. §50(v) "the largest prime factor of x" with field "all integral values of x": undefined for x=0,±1; presumably integral x with |x|>1 intended.
88. §54 "the nth prime is odd if n > 2, n = 2 being the only exception": should read n > 1, n = 1 being the only exception (p_1=2, p_2=3); translated as printed with a translator's footnote.
89. §54 "phi(n) has the property P if n > n_N" tacitly assumes n_N is the largest exceptional value (and N>=1).

## ch04-01（exercises）

90. §54 of the text (quoted in solution (ii) above) says the nth prime is odd for n > 2 with n = 2 the only exception; correctly n > 1 with n = 1 the only exception.

## ch04-02（translation）

91. 习题 XXIII 第 2 题原文把 1 列入素数（"let them be 1, 2, 3, 5, ..."），并称 p_n>n 对 n=1,2,3 除外；按现代定义 1 不是素数，欧几里得证明应改为：有限个素数之积加 1 必有不在表中的素因子，且 p_n>n 对一切 n 成立。译文照原文译出，解答中按现代定义纠正。
92. 习题 XXV 第 12 题 (b) 题面作 0.00001（.00001），而方括号提示中作 0.000001（.000001），两者不一致；提示中的数值 1,000,001 与 0.000001 相符，故题面疑漏一个 0。译文照原文译出，解答中两种读法都求解。
93. 习题 XXV 第 12 题提示称使 (n+1)/n^2<0.000001（n>=n_0）成立的最小 n_0 是 1,000,002；实际 n=1,000,001 时 (n+1)/n^2=1000002/1000002000001<0.000001，故该最小值应为 1,000,001。最终答案 1,000,001 不受影响。
94. 习题 XXIII 第 7 题原文称 |phi(n)|<1/n；当 sin nθπ=±1 时只能得到 |phi(n)|=1/n，故应为 |phi(n)|<=1/n。译文照原文译出。

## ch04-02（exercises）

95. 习题 XXIII 第 2 题原书把 1 列入素数；解答按现代定义纠正（1 不是素数，p_n>n 对一切 n 成立）。
96. 习题 XXIII 第 7 题原书 |phi(n)|<1/n 应为 <=1/n。
97. 习题 XXV 第 12 题 (b) 题面 0.00001 与提示 0.000001 不一致，疑题面漏一个 0；解答两种读法都给出（n_0=100001 与 n_0=1000001）。
98. 习题 XXV 第 12 题提示中 (n+1)/n^2<0.000001 的最小 n_0 应为 1000001 而非 1000002；最终答案不受影响。

## ch04-03（translation）

99. §63 注记公式中底本转录宏 \DPtypo{\phi}{\psi} 表示原印 \phi(n) 应作 \psi(n)，译文已按更正后的 \psi(n) 译出。
100. §64 结果 3 中底本转录宏 \DPchg{\infty}{+\infty} 表示 \infty 已改为 +\infty，译文按 +\infty 译出。
101. §65 中 (3\ia)/(3\ib) 及例 (a)(b)(c) 的原书字母编号，译文写作 (3a)/(3b) 与 (a)(b)(c)。

## ch04-04（translation）

102. §74 式 (3) 原文作 (a^s-1)/s，其中 a 应为 \alpha （原文 "the inequality ... \frac{a^{s}-1}{s}"），照译保留并在此记录。
103. §70--§71 与 §73--§74 在原书中置于小字 Remark 环境内， 译文按正文排版，内容无删减，仅字号与原书不同。

## ch04-05（translation）

104. §75 "n(\sqrt[n]{\beta}-1)=-n(\sqrt{\alpha}-1)/\sqrt[n]{\alpha}" 原文漏写根指数 n，应为 \sqrt[n]{\alpha}，译文已改正。
105. §75 设 \beta<1 时实际用了 \beta=1/\alpha>0，即默认 0<\beta<1。
106. §77(11) 逆命题需默认 K>0（且 u_n,v_n 非负），原文未明言。
107. XXIX.2 分子第二项原文作 a_1...a_n，应为 a_1...a_m，译文已改正。
108. XXIX.7 "all the digits a_r are positive" 应为非负（数字可为 0）；不等式 a_r>b_r.b_{r+1}... 记法含混，尾随 9 的例外见解答册。
109. XXIX.9 所给小数首位为 1，但按题面规则 n=1 非素数首位应为 0；其余各位与素数位置相符。
110. XXX.3 未写明收敛条件 -1<r<1，|r|>=1 时通项不趋于 0。
111. XXX.7 原文 s=1+r(1+r^2+...) 漏写 r 项，应为 1+r(1+r+r^2+...)，译文已改正。
112. XXX.12 r=1 时 1/(1-r) 无定义，"较小者"应理解为 a_0+a_1+...（见解答册）。
113. XXX.15 提示不等式对 n=0 无意义、n=1 取等号，应为 n>=1 时 u_n>=1/{n(a+b)}。

## ch04-05（exercises）

114. 原书分子第二项作 a_1...a_n，应为 a_1...a_m。
115. 原书提示的论证需先取素数位置；所印小数首位与题面规则不符。
116. 原书 s=1+r(1+r^2+...) 漏写 r 项。
117. 原书 r=1 时 1/(1-r) 无定义，须作如上理解。
118. 原书提示不等式对 n=0 无意义、n=1 取等号，应写作 n>=1 时 >=。

## ch04-06（translation）

119. §81 原文 "if phi(n) is bounded below, that is to say if there is a number k such that phi(n) <= k for all values of n" 中不等号疑误，应为 phi(n) >= k；译文照译并加译注。
120. 习题 XXXI 第 18 题原文 lim 未写明 n\to\infty，译文照译。
121. 习题 XXXII 第 7 题原文区间记号 \DPmod{(-1,1)}{[-1,1]} 依上下文取 [-1,1]。

## ch04-06（exercises）

122. 习题 XXXII 第 7 题 (甲) 中原书只说"读者可同样讨论"，上文结论 p 偶 q 奇时与皆奇时相同、p 奇 q 偶时 m=lambda=-1, Lambda=M=1，为解答者补证，非原书明文。

## ch04-07（translation）

123. 杂题3--4中 psi(n)=(1-1/n)^{-n} 在 n=1 时无定义，应理解为 n>=2（phi 从 n=1 起）。
124. 杂题19(2) 原书 cos(phi)=-sqrt{b^2/(ac)} 应为 cos(phi)=-b/sqrt(ac)（b<0 时符号有误）； 且 z^n 的系数分母应为 a*rho^{n+2}*sin(phi)，原书作 a*rho^{n+1}*sin(phi)，少一因子 rho （取 n=0 检验：系数应为 B/c，原书公式给出 B/(a*rho)）。译文照原书，解答册中更正。
125. 杂题30 未注明 theta 不是 2pi 的倍数；theta=2k*pi 时 c_n=n+1/2，平均趋于 +infty， cot(theta/2) 亦无意义。解答册中补明条件。
126. 习题XXXIII第1--2题默认 r>=0（r 为模）；r<0 时结论须以 |r| 与 theta+pi 改述。

## ch04-07（exercises）

127. 杂题3--4 psi(n) 在 n=1 无定义，应从 n>=2 起理解。
128. 杂题19(2) 原书 cos(phi)=-sqrt{b^2/(ac)} 应为 -b/sqrt(ac)； z^n 系数分母应为 a*rho^{n+2}*sin(phi)，原书少一因子 rho。本解答已更正。
129. 杂题30 须 theta 不是 2pi 的倍数；theta=2k*pi 时 c_n=n+1/2， (c_1+...+c_n)/n 趋于 +infty，cot(theta/2) 无意义。
130. 习题XXXIII第1--2题默认 r>=0。

## ch05-01（translation）

131. §92 "whether or no" [sic] 应为 "whether or not"（是否），译文照义译作「是否」。
132. §95 先设 x<a 并推出左极限不大于 phi(a)，但原书写作 lim_{x->a+0} phi(x)=phi(a+0)，
133. 随后又说 phi(a-0) 可类似定义；左右记号疑互换，应为 lim_{x->a-0} phi(x)=phi(a-0)。
134. 译文照原书公式排印，未擅改。另：该段由 x<a 推出极限 <= phi(a) 用到 phi 在 a 处有定义，
135. 且稳步递增在含 a 的邻域内成立。
136. 习题 XXXV 第 8 题提示中 (-1)^m 对一般有理数 m 无意义；a<0 时须按 m=p/q（既约）分母奇偶
137. 讨论实值定义域，详见习题解答。原书题面未作此限定。

## ch05-01（exercises）

138. 习题 XXXV 第 8 题原书提示 (-1)^m 对一般有理数 m 无意义，a<0 时须按既约分母奇偶
139. 讨论定义域；解答已补正，译文照原书排印并在译文文件末尾注释。

## ch05-02（translation）

140. §98/§99 原书旧式闭区间记号 (a,b)、(\epsilon,1-\epsilon)、(\xi-\epsilon,\xi+\epsilon) 按现代记号译作 [a,b] 等（Gutenberg 现代化版亦然）；原书大写 Delta 为函数值容差、 小写 epsilon 为自变量范围，与现代习惯相反，译文保留原记号。
141. XXXVI.2 "m any integer (zero included)" 未声明 a\ne 0；m\le 0 且 a=0 时 右端 ma^{m-1} 无意义（见解答）。
142. XXXVII.7 断言有理函数在分母根处必趋于无穷，须假定 P、Q 无公因式 （即 P(a)\ne 0）；有公因式时只是无定义的可去型简单不连续（见解答）。
143. XXXVII.21 中 p/q 须理解为既约分数（否则函数值依赖表示法而非良定）； 且 x=1 处实际连续，与题面"正的有理值皆不连续"的断言不符（见解答）。

## ch05-02（exercises）

144. 原题未声明 m\le 0 时须 a\ne 0；a=0 时右端 ma^{m-1} 无意义。
145. 原书提示只列 x=1,1/2,1/3,1/4 四处无定义，漏了分子分母同为零的 S(x)=0 的三点（分别在 (1/4,1/3)、(1/3,1/2)、(1/2,1) 内）；x\to0 的极限不受影响。
146. 原题未明说 P、Q 互素；有公因式时分母根处只是可去型简单不连续， 并不趋于无穷。
147. 原题断言该函数在一切正有理点不连续，但 x=1 处 phi(1)=1 且极限为 1， 实际连续；且 p/q 须为既约分数函数才良定。x=0 处亦不连续，题面未提。
148. XXXVII.22 原题指向第 IV 章习题 XXXI 全组（含构造题与未判定题）， 其中 XXXI.16 无理点处极限存在性原书未判定、XXXI.18 只对整数变量有意义， 解答中已分别注明，不能给出无条件的完整分类。

## ch05-03（translation）

149. §101 Theorem 1 statement in source reads "such that phi(xi) is positive throughout the interval", where phi(xi) must be phi(x) (as the proof shows); translated as phi(x). / §101 定理 1 原文作“phi(xi) 在整个区间上为正”， 应为 phi(x)，译文已按证明改正。
150. Examples XXXVIII.5 does not state that p/q is in lowest terms with q>0, without which phi is not well defined; bracketed clarification added. / 习题 XXXVIII 第 5 题未说明 p/q 为既约分数且 q>0，否则 phi 定义不明确； 译文以方括号补明。

## ch05-03（exercises）

151. Examples XXXVIII.5 does not state p/q in lowest terms, q>0; assumed here, otherwise phi is not well defined. The statement also tacitly assumes a<b. / 习题 XXXVIII 第 5 题未说明 p/q 为既约分数且 q>0，此处按此理解，否则 phi 定义不明确；题面还默认 a<b。

## ch05-04（translation）

152. §108 末段原书作正方形 $\xi-\epsilon\le x\le\xi+\epsilon$、 $\eta-\epsilon\le y\le\eta+\epsilon$ 及区间 $\xi-\epsilon_1\le x\le\xi+\epsilon_1$， 其中 $\xi,\eta$ 应为 $a,b$（square/interval centred at $(a,b)$/$a$）。
153. §109 例 $y^3=x$ 的反函数原书作 $x=\sqrt[3]{y}$，应为 $y=\sqrt[3]{x}$。
154. §109 全局情形原书作 “$F(y)$ is positive and steadily increasing”， “positive” 疑衍（positivity is irrelevant）；其结论中 “as $x$ increases from $a$ to $b$” 的 $x$ 应为 $y$。
155. 底本 Remark 环境自 §107 延续至 §109 末，译文在 §107 后关闭， §108、§109 按正文排（structural markup error in source）。
156. 杂题 2 中 $P(x+\lambda)-P(x)$ 最终与 $a$ 同号须 $\lambda>0$ （且 $n\ge1$）；$\lambda<0$ 时符号相反，$\lambda=0$ 时差为零。
157. 杂题 7 极限原书作 $(ac-b^2)/2a$，应为 $(ac-b^2)/(2a^{3/2})$ （并须 $a>0$）。
158. 杂题 14 的结论只对 $x\to0^+$ 成立；双侧 $x\to0$ 时左右极限符号相反。
159. 杂题 15 须约定 $p/q$ 为既约分数且 $q>0$，否则 $1/q$ 不唯一。
160. 杂题 17 公式中 $-\frac12[2x]$ 应为 $+\frac12[2x]$。
161. 杂题 25 在 $y=1$ 处、杂题 26 在 $y=1$ 处，所说“最小正根” 实为该分支在端点的连续延拓值 $0$，并非字面上的最小正根（见解答）。

## ch05-04（exercises）

162. 原书称 $\lambda$ 为任意常数时差分最终与 $a$ 同号，不确； 须 $\lambda>0$。反例 $P(x)=x$、$\lambda=-1$，差分恒为 $-1$。
163. 原书极限作 $(ac-b^{2})/2a$，应为 $(ac-b^{2})/(2a^{3/2})$； 原书亦未声明 $a>0$。已用 SymPy 级数展开核对。
164. 若按双侧 $x\to0$ 理解，$a>1$ 时右极限为 $+\infty$、 左极限为 $-\infty$，并不趋于 $\infty$；原书结论只对 $x\to0^{+}$ 成立。
165. 原书公式作 $\frac12-x-\frac12[2x]-\frac12[1-2x]$， $[2x]$ 前符号应为 $+$；按原书公式在 $x=\frac12$ 处得 $-\frac12$、 在 $x=1$ 处得 $-1$，与题面函数不符。
166. $y=1$ 时 $\sin x=x$ 无正根，延拓值 $0$ 并非字面上的 “最小正根”；原书说法应理解为该分支在 $[0,1]$ 上的连续延拓。
167. $y=1$ 时 $\tan x=x$ 的最小正根约为 $4.493$（在 $(\pi,3\pi/2)$ 内）， 并非 $0$；原书说法应理解为 $(0,\pi/2)$ 内分支在 $y=1$ 处的连续延拓。

## ch06-01（translation）

168. §113 (6) 链式法则的证明把差商写成 {F(y+k)-F(y)}/k 与 k/h 之积，默认 k\ne 0；但当 h\to 0 时 k 可能无穷多次取零，此时该分解无意义，证明需另行处理 k=0 的情形（定理本身成立）。源文件转录者注亦指出这一点。 / The proof of the chain rule in §113 (6) writes the difference quotient as a product involving {F(y+k)-F(y)}/k, tacitly assuming k\ne 0; but k may vanish infinitely often as h\to 0, so the case k=0 needs separate treatment (the theorem itself is true).

## ch06-02（translation）

169. 习题 XLII 第 2 题原书公式右端漏因子 2，正确结果应为 2[(ax+b)(Bx+C)-(bx+c)(Ax+B)]/(Ax^2+2Bx+C)^2（译文照原书译出，解答册中已订正）。 / In Ex. XLII.2 the printed formula lacks a factor 2 on the right-hand side; the correct result is 2[(ax+b)(Bx+C)-(bx+c)(Ax+B)]/(Ax^2+2Bx+C)^2 (translated as printed; corrected in the solutions).
170. 习题 XLI 第 7 题须假定 a,b,c 为实数；且当 a=b=c 时原方程化为 3/(x-a)=0，根本无根，相等的根只是去分母后二次方程的（增）根。 / Ex. XLI.7 requires a,b,c real; and when a=b=c the equation becomes 3/(x-a)=0, which has no root at all -- the equal root belongs only to the cleared quadratic and is extraneous.
171. 习题 XLII 第 3 题须假定 R=P/Q 已约成最简形式（P 与 Q 互素）；否则结论不成立，如 P=Q=(x-\alpha)^m 时 R'=0。 / Ex. XLII.3 requires R=P/Q in lowest terms (P,Q coprime); otherwise it fails, e.g. P=Q=(x-\alpha)^m gives R'=0.
172. 习题 XLI 第 10 题（多项式罗尔定理）的证明须假定 \phi 为实系数多项式、\alpha,\beta 为相异实根；原文未明言。 / The proof of Ex. XLI.10 (Rolle's theorem for polynomials) tacitly assumes \phi has real coefficients and \alpha,\beta are distinct real roots.

## ch06-02（exercises）

173. XLI.7 须假定 a,b,c 实数；a=b=c 时原方程无根，等根只是去分母后二次方程的增根。 / XLI.7 needs a,b,c real; when a=b=c the original equation has no root, the equal root being extraneous.
174. XLII.2 原书公式右端漏因子 2，正确结果见上。 / XLII.2 as printed lacks a factor 2 on the right-hand side; correct result above.
175. XLII.3 须假定 P,Q 互素。 / XLII.3 requires P,Q coprime.

## ch06-03（translation）

176. XLV.13 third formula as printed lacks the square on d2y/dx2; correct form is d3x/dy3 = -{ (d3y/dx3)(dy/dx) - 3 (d2y/dx2)^2 } / (dy/dx)^5. Translated as printed; see solutions.
177. XLIV.7 and XLIV.9 as printed hold only on intervals where the sign works out (e.g. x>0 in XLIV.7; X>0, X'<0 in XLIV.9) for principal branches; see solutions.
178. XLV.11 final formulae with arctan(a/x) need x>0 (principal value); in general theta must be the angle with cos=x/rho, sin=a/rho, not principal arctan(a/x) when x<0.

## ch06-03（exercises）

179. XLIV.15 omits threshold a=1 (xi=0 limiting case).
180. XLV.13 printed form lacks square on d2y/dx2; correct form derived above.

## ch06-04（translation）

181. §123 定理 D 的证明中，原书在 phi''(xi)<0 时写 phi'(x) 在 xi 左侧为负、右侧为正， 与定理 A 应用于 phi' 所得符号恰好相反（应为左侧为正、右侧为负）；译文照译。
182. 习题 XLVI 第 14 题原书作 "the maxima and maxima"，第二个 maxima 疑为 minima 之误；译文照译。
183. 习题 XLVI 第 19、21 题原书分式排版省略分母括号，译文按通常读法补明分母为乘积。
184. 习题 XLVI 第 15 题原书公式 y-(a/A)=(lambda x+mu)/{A(Ax^2+2Bx+C)} 中 lambda x 应为 2 lambda x（因 A(ax^2+2bx+c)-a(Ax^2+2Bx+C)=2(bA-aB)x+(cA-aC)）； 译文照译，解答册中用改正后的仿射变换。

## ch06-04（exercises）

185. 习题 XLVI 第 14 题原书 "the maxima and maxima" 第二个 maxima 疑为 minima 之误，解答按极大值与极小值处理。
186. 习题 XLVI 第 15 题原书公式分子 lambda x 应为 2 lambda x，解答中已改正并说明。
187. 习题 XLVI 第 20 题 "maximum value" 为局部极大值 2/27；x->-1+ 时函数 ->+infty，无全局最大值。

## ch06-05（translation）

188. §127(3) 原文 "actually finding phi'(x)" 应为 phi(x)，译文已按 phi(x) 译。
189. §128 公式(6) 原文第二式被积式作 x/sqrt(1-x^2) 且缺 dx，应为 dx/sqrt(1-x^2)（其积分才是 ±arcsin x），译文已改正。
190. §130 后段变量由 gamma,delta 换成 lambda,mu，与前文两项之和的记号不一致（两式本身成立）；译文照原文保留。
191. 习题 XLVIII.1 中 X=ax^2+bx+c 应为 ax^2+2bx+c；Delta>0 时 arctan 项系数 D/(2a sqrt(Delta)) 应为 D/(a sqrt(Delta))。译文照原文保留，解答中改正。
192. 习题 XLVIII.4 中 A' 公式里的 P(a) 应为 P(alpha)。译文照原文保留，解答中改正。
193. 习题 XLVIII.6 第六式 (x^2+b)^2 疑为 (x^2+b^2)^2 之误（与前后各式记号不一致）；译文照原文保留，解答按原文求解并附改读结果。 NOTE: 源块末尾的 \begin{Remark} 为下一块的开头，本块未译。

## ch06-05（exercises）

194. XLVIII.1 原书 X=ax^2+bx+c 应为 ax^2+2bx+c；Delta>0 时系数 D/(2a sqrt(Delta)) 应为 D/(a sqrt(Delta))。
195. XLVIII.4 原书 A' 公式中 P(a) 应为 P(alpha)。
196. XLVIII.6 第六式 (x^2+b)^2 疑为 (x^2+b^2)^2；解答按原文求解并附改读结果。

## ch06-06（translation）

197. §139 footnote text in source reads "putting $u/\sqrt{\gamma+\delta u^2}=u$, i.e. $1/\sqrt{\gamma t^2+\delta}=v$"; the first $=u$ should be $=v$. Translated with the correction.
198. §135 (2) reuses $a$ both as the coefficient in $y^2=ax^2+2bx+c$ and as the positive constant in $x^2\pm a^2$; translated as in the original.
199. Examples XLIX.13 as printed, $4x=-(b/a)\{t+(1/t)\}^2-(d/c)\{t-(1/t)\}^2$, does not rationalise both roots (e.g. $a=c=d=1$, $b=0$ gives $cx+d=1-\{t-(1/t)\}^2/4$, not a square of a rational function); the second sign should be $+$. Translated as printed; see exercises.
200. Examples L.6 as printed, $x=(1+y^2)/(3-y^2)$ does not rationalise $\int dx/(x\sqrt{3x^2+2x+1})$ (it gives $3x^2+2x+1=2(y^4+2y^2+9)/(3-y^2)^2$); a correct Euler substitution is $x=2(y-1)/(3-y^2)$. Translated as printed; see exercises.

## ch06-06（exercises）

201. XLIX.13 printed substitution has $-(d/c)\{t-(1/t)\}^2$; with the minus sign, e.g. $a=c=d=1$, $b=0$, $cx+d=1-\{t-(1/t)\}^2/4$ is not the square of a rational function. The sign should be $+$.
202. L.6 printed substitution $x=(1+y^2)/(3-y^2)$ does not rationalise the integral; see above. A correct substitution is $x=2(y-1)/(3-y^2)$.

## ch06-07a（translation）

203. §146 原文作 "PP' + sqrt(PR^2+RP'^2) = h sqrt(1+k^2/h^2)"，其中 "+" 应为 "="， 且 h<0 时右端应为 |h| sqrt(1+k^2/h^2)；译文已按改正后的式子译出并注明取 h>0。
204. 习题 LIII 第 3 题在 a+b>0 的假设下 a^2=b^2 只能是 b=a>0， 原文所说化为 cosec^2(x/2) 的情形（b=-a）与 a+b>0 不相容；照译，解答中已说明。
205. 习题 LIV 第 12 题原题 F(t)=a\int\sqrt{1-e^2\sin^2 t}\,dt 与 x=a\cos t、y=b\sin t 不对应（t=0 处弧长元应为 b\,dt 而非 a\,dt）； 照译，解答中已给出改正形式 a\int\sqrt{1-e^2\cos^2 t}\,dt。

## ch06-07a（exercises）

206. 原题在 a+b>0 下仍提 cosec^2(x/2) 的情形，该情形对应 b=-a、a+b=0，与假设矛盾。
207. 原题 F(t)=a\int\sqrt{1-e^2\sin^2 t}\,dt 与 x=a\cos t,y=b\sin t 不对应（t=0 处应为 b 而非 a）；应为 a\int\sqrt{1-e^2\cos^2 t}\,dt， 或把参数原点移到短轴端点。

## ch06-07b（translation）

208. 第12题原书作 a^2d-3abc-2b^3；经反函数求导验算，能与反函数对应量成简单比例的是 a^2d-3abc+2b^3（见解答册该题注）。译文照原书。

## ch06-07b（exercises）

209. 原题称 0<=x<=pi/2 且三阶导数皆正；mu>1 时函数在 arcsin(1/mu) 以后无定义，且 phi''(0)=0。
210. e^2=1 时结论不成立（积分恒为 tan(x/2) 的有理函数）；原题应默认 e^2<1。

## ch07-01（translation）

211. LV.3 源文件作 $-h^{3}\frac{3!}\cos x$ 与 $(-1)^{n}h^{2n}\frac{2n!}\sin(x+\theta_{2n}h)$，分母排版有误；应为 $-h^{3}/3!\cos x$ 与 $(-1)^{n}h^{2n}/(2n)!\sin(x+\theta_{2n}h)$，译文已按正确公式译出。/ Source LV.3 has malformed fractions; corrected to $-h^3/3!$ and $h^{2n}/(2n)!$.
212. LVI.1 源文件作 $|f^{n}(x)|\le1$，应为 $|f^{(n)}(x)|\le1$；且 $|R_{n}|\le h^{n}/n!$ 应为 $|h|^{n}/n!$（$h$ 可为负）。译文已改正。/ Source LVI.1: $|f^n(x)|$ should be $|f^{(n)}(x)|$, and $|R_n|\le h^n/n!$ should be $|h|^n/n!$.
213. LV.8 源文件 1.414...（数字残缺） 中数字残缺且方括号未闭合；$577/408=1.41421\dots$，译文作 $1.4142\dots$ 并补闭合括号。/ Source LV.8 digit garbled and bracket unclosed; corrected.
214. LV.14 源文件 "if the $f^{(n)}(x)$ is continuous" 中 "the" 为衍字（转录者已注 [sic]），译文按 "if $f^{(n)}(x)$ is continuous" 译出。

## ch07-01（exercises）

215. LV.4 原书称区间不含 $0$ 时公式对一切实数 $m$ 成立；区间在负半轴上时非整数次幂在实数范围内一般无定义，应要求区间位于正半轴（或 $m$ 为整数/分母为奇数的有理数）。跨过 $0$ 且 $m-n>0$ 的说法同样需以 $f$ 的各阶导数在区间上存在为前提。/ LV.4 needs the interval in $(0,\infty)$ for arbitrary real $m$.
216. LV.12 原书未加条件 $f^{(n+1)}(x)\ne0$；若 $f^{(n+1)}(x)=0$ 结论一般不成立。反例：$f(t)=t^{n+2}$、$x=0$ 时 $\theta_{n}=\sqrt{2/\{(n+1)(n+2)\}}\ne1/(n+1)$（如 $n=1$、$f(t)=t^{3}$ 时 $\theta_{1}=1/\sqrt3\ne1/2$）。/ LV.12 needs $f^{(n+1)}(x)\ne0$.

## ch07-02（translation）

217. §150 情形 (4) 原书作 "as x -> 0"，应为 "as x -> \xi"；译文已改正。(In §150 case (4) the original reads "as x -> 0" for "as x -> \xi"; corrected in translation.)
218. LIX.5 提示中判别量源文件经转录校订为 {pq(p-q)}^2，原印本作 {pq(p-q)}；译文按校订后的平方形式。(The discriminant quantity in LIX.5 is corrected to {pq(p-q)}^2.)
219. LIX.9 脚注所指页码源文件经校订为 p.266（原印本误作 272）；译文作第 266 页。

## ch07-02（exercises）

220. LVIII.2 第二个极限在 n=0 或 n=\pm1 时分子分母恒为零、商无定义；原书未注明，解答中已说明。
221. LIX.5 的结论为一般情形；除法后分子一次项系数为零等退化情形（如 LIX.6 后两条曲线）拐点个数不同，解答中已说明。
222. LIX.9 原书曲率半径公式带符号（\eta_2<0 时为负）；解答中同时给出绝对值形式。

## ch07-03（translation）

223. §154 opening: source writes \phi(x+h)-\phi(x)=h f'(x+\theta h) and \delta y=f'(x+\theta\delta x)\delta x, with f' where \phi' is meant (y=\phi(x)); translation prints \phi' in both places.
224. §153 proof divides by \xi and \eta without treating \xi=0 or \eta=0; the conclusion is unaffected (see exercise solutions, LXI preamble note is not in the original). LXII.8--9: subscripts f_a', f_b', f_{x_0}', f_{y_0}' denote partial differentiation with respect to the first/second argument, as glossed.

## ch07-03（exercises）

225. LXII.9 as stated degenerates to 0=0 at a singular point f_x'=f_y'=0; the tangent formula presupposes a non-singular point. No other discrepancy with the answers/hints printed in the original was found: LXI.1 and LXII.2,3,4,5,6,8 formulae were verified as printed.

## ch07-04（translation）

226. §156 下和 s 的展开式原书末项作 m_n\delta_n；子区间为 \nu=0,\dots,n-1，末项应为 m_{n-1}\delta_{n-1}，译文已改正。(In §156 the last term of s is printed m_n\delta_n; it should be m_{n-1}\delta_{n-1}.)
227. §156 证明 j=J 时原书称 S-s=(S-J)+(J-j)+(j-s) 右端三项皆为正数（positive）；严格说应为非负数，译文作“非负”。(The three terms are non-negative, not necessarily positive.)
228. §156 注记中 s、S 作为包含于/包含曲边区域的矩形面积，几何说法默许 f\geq 0（如图 47、48）；f 取负值时应理解为带符号的和。
229. LXIII.1 未注明 n\ne -1（及 x^n 的定义域条件）；LXIII.2 未注明 m\ne 0；LXIII.8 未注明 a,b\ne 0；LXIII.10 未重述 m,n 为正整数。解答中均已补明并处理例外情形。
230. LXIV.3 更一般的积分 \int_a^b x^m dx 未注明 m=-1 为例外情形，此时极限为 \log(b/a)；解答中已单独处理。

## ch07-04（exercises）

231. LXIII.1 原书未注明 n\ne -1 及定义域条件；LXIII.2 未注明 m\ne 0；LXIII.8 未注明 a,b\ne 0；LXIII.10 未重述 m,n 为正整数。以上均已在解答中补明，例外情形的积分值一并给出。
232. LXIII.7 中 |a|<|b| 时原书只说被积表达式有无穷大；实际上该奇点不可积，反常积分发散。a<0 且 -a>|b| 时积分值为 -\pi/\sqrt{a^2-b^2}。
233. LXIV.3 中 m=-1 为例外情形，\int_a^b x^{-1}dx=\log(b/a)，原书未注明；解答中已单独处理。

## ch07-05（translation）

234. LXV.2 原文 "according as n is odd or or even" 中 or 重复，译文按 "odd or even" 处理。
235. LXV.12 原书提示用 2+3u^2 代替后只能得到上界约 0.596，不足以推出 0.595；题面结论本身为真，解答中已加密估计。
236. LXVI.8 未注明 n>1；n=1 时 1/{2(n-1)} 无意义，结论应理解为 n>1。
237. LXVI.19 未注明 a<b；若 a>b 左端为负而右端为正，公式应理解为 a<b（或取绝对值）。

## ch07-05（exercises）

238. 原书提示的估计只给出上界约 0.596，不足以推出 0.595；上文已分段加密。
239. 原书未注明 n>1。
240. 原书未注明 a<b。

## ch07-06a（translation）

241. §164 原文 "f(x) = \psi(x) + i\psi(x)" 经底本校订为 \phi(x)+i\psi(x)，译文从校订。
242. §164 证明中原文左端印作 \int_a^b f\,dx = |\lim\sum f_\nu\delta_\nu|，左端漏绝对值号，应为 |\int_a^b f\,dx|；译文已补。不等式 (1) 还须理解为 a<b（原文未明说）。
243. 杂题 6 原文 f^{(5)}(a) 经底本校订为 f^{(5)}(\alpha)，译文从校订。
244. 杂题 9 题面只说前 n-1 阶导数在 x=0 为零，未说 F(0)=0；若 F(0)\ne 0 结论不成立（如常值函数），须补 F(0)=0。译文照译，解答中注明。
245. 杂题 11 一般公式漏因子 (-1)^n：由第 10 题应为 x^{n-m}\Delta_h^n x^m\to(-1)^n m(m-1)\dots(m-n+1)h^n（如 n=m=1 时左端为 -h 而题面给出 h）。译文照译，解答中更正；特别情形 n=2 不受影响。
246. 杂题 13 曲率半径公式给出的是带符号的半径，几何半径应取绝对值 |x'y''-x''y'| 作分母；译文照译，解答中注明。
247. 杂题 15 "圆是唯一在每一点都具有这一性质的曲线" 须排除直线（曲率恒为零的退化情形）；"圆锥曲线上只有各轴端点" 须排除圆（圆上每一点都具有该性质）及退化圆锥曲线。译文照译，解答中注明。

## ch07-06a（exercises）

248. 杂题 9 题面漏 F(0)=0 的假设，本解答已补上并说明；无此假设结论不成立。
249. 杂题 11 一般公式漏因子 (-1)^n，本解答已更正；特别情形 n=2 的答案 -1/4 与题面一致。
250. 杂题 13 题面曲率半径为带符号半径，几何半径须取绝对值，本解答已注明。
251. 杂题 15 "圆是唯一" 须排除直线，"圆锥曲线只有轴端点" 须排除圆与退化圆锥曲线，本解答已注明。

## ch07-06b（translation）

252. 第 21 题源文作 $by_{2}$（"ax^{2} + 2hxy + by_{2}"），应为 $by^{2}$；译文照原样保留，解答按 $by^{2}$ 处理。
253. 第 35 题 $a<0$ 时源文公式作 $\frac{-2}{\sqrt{-a}}\arctan\{X\sqrt{-a}\}$，符号有误：当 $x_{1}>x_{0}$ 时左端为正、右端为负，应为 $\frac{2}{\sqrt{-a}}\arctan\{X\sqrt{-a}\}$；译文照原样保留，解答中已改正并注明。
254. 第 46 题源文说 $M$ 是 $\phi^{(4)}(x)$ 的最大值（"the maximum of $\phi^{(4)}(x)$"），应为 $|\phi^{(4)}(x)|$ 的最大值；且误差界严格小于号应为小于或等于（如 $\phi$ 为二次多项式时梯形公式误差可取等号）。译文照原样保留，解答中已注明。
255. 第 48 题方括号中分段辛普森结果源文作 $0.7853916\dots$，实际计算为 $0.78539216\dots$（见解答），小数第 6 位起有误；译文照原样保留。

## ch07-06b（exercises）

256. 第 35 题源文 $a<0$ 公式为 $\frac{-2}{\sqrt{-a}}\arctan\{X\sqrt{-a}\}$，应为正号。
257. 第 48 题源文分段辛普森结果 $0.7853916\dots$ 应为 $0.78539216\dots$。
258. 第 21 题源文 $by_{2}$ 应为 $by^{2}$，本解答按 $by^{2}$ 处理。
259. 第 24、25 题的加法公式字面上对一切值不成立（反正切公式在 $xy>1$ 时差 $\pm\pi$；椭圆积分公式在 $f(x)+f(y)>f(1)$ 时须换分支），解答中已注明局部成立的范围。
260. 第 29 题在 $\alpha\equiv\beta\equiv\gamma\equiv0$ 的退化情形下、仅假设导数连续时命题不成立（支集互不相交的光滑函数为反例），解答中已注明。
261. 第 46 题源文 $M$ 应为 $|\phi^{(4)}(x)|$ 的最大值，误差界的严格小于号应为小于或等于。

## ch08-01（translation）

262. §165 formula as printed reads u_m+...+u_n = \sum_m^n \phi(\nu); the right-hand side should presumably be \sum_m^n u_\nu. Translated as printed with a translator's footnote.
263. §168 "if either function tend to a limit greater than unity" [sic] for "tends"; grammar only, translated normally.
264. Ex. LXVIII.4: as printed the indexing of \sum u_n, \sum v_n is ambiguous; with indices from 0, w_0 would involve infinitely many pairs (l=0 or m=0) and terms with a zero index would be omitted. The statement is correct with indices from 1 (cf. the §165 footnote referring to this exercise); see the solutions file.

## ch08-01（exercises）

265. Ex. LXVIII.4 as printed does not state the starting index; with indices from 0, w_0 would involve infinitely many pairs and zero-index terms would be omitted. Solved above with indices from 1, as indicated by the §165 footnote referring to this exercise. The hint/answer values in Ex. LXVII.8 were checked numerically: r=.9 partial sum 5.457734..., error bound 0.002830... < .003, giving 5.46 to 2 places, consistent with the book.

## ch08-02（translation）

266. §172 原文 "for all values of n. or at any rate" 句点应为逗号（底本已以 DPtypo 标出），译文按逗号处理。/ §172: full stop after "n" should be a comma.
267. §173 原文 "n_3-n_1>1/2 n_3" 中 n_1 应为 n_2（底本已标出），译文已改正。/ §173: n_1 should be n_2.
268. 习题 LXIX 第 2 题提示中 "whenever u is a perfect square" 的 u 应为 n（底本已标出），译文已改正。/ LXIX.2: u should be n.
269. §175 备注中积分上下限原作 \int_{2^n}^{2^{n-1}}，应为 \int_{2^{n-1}}^{2^n}（底本已标出），译文已改正。/ §175 remark: integral limits reversed in original.
270. §174 称 v_2+...+v_n 趋于"正的"极限；若允许 phi 恒为正常数（与 §172 的 u_{n+1}<=u_n 相容），则 v_nu 恒为 0、极限为 0。故此处 steadily 须按严格递减理解，译文照译并在此注明。/ §174: "positive limit" needs strict decrease; for constant phi the limit is 0.
271. 习题 LXX 第 3 题题面作 m>0，但 m<1 时不成立（如 m=1/2 时首项 4>RHS 3）；应为 m>=1（或正整数）。题面照译，解答中指出。/ LXX.3: as stated for m>0 false when m<1; needs m>=1.

## ch08-02（exercises）

272. LXX.3 as stated for m>0 is false for 0<m<1 (m=1/2: first term 4 > RHS 3); needs m>=1.
273. LXXI.3 needs t>0; for t<0 the stated criterion fails (e.g. t=-2, s=-3/2).

## ch08-03（translation）

274. LXXIII 第3、4题 cos(alpha x+beta) 型结论需 alpha ne 0；alpha=0 时积分一般发散到 +-infty（或恒为零），原书未明言，译文照译，解答中注明。
275. LXXIV 第6题提示中 kappa 应为 |rho| 在区间上的最大值（原文 "greatest value of rho"），且 rho 即 phi(t)-k 未明写；译文照译。
276. LXXV 第3、4题公式 m!(n-2)!/(m+n-1)! 需 n>=2；n=1 时积分发散、(n-2)! 无意义，原书未明言，译文照译，解答中注明。

## ch08-03（exercises）

277. 原题未明言 alpha ne 0。
278. 原书提示中 kappa 应为 |rho| 的最大值，rho=phi(t)-k 未明写；解答已补正。
279. 原题公式需 n>=2，n=1 时积分发散。
280. 同第3题，公式需 n>=2。

## ch08-04（translation）

281. 习题 LXXVI 第 1 题原书两处作 \int_{a-\epsilon}^{A}（"a-\epsilon"）， 应为 a+\epsilon（下限须在 a 的右侧）；译文照原书保留，解答册中按 a+\epsilon 处理。
282. Ex. LXXVI.1 has a-\epsilon twice for a+\epsilon; kept in translation, corrected in solutions.
283. 习题 LXXVI 第 13 题结论"当且仅当 0<s<t"须假定 t>0；t<0 时收敛条件为 t<s<0。
284. Ex. LXXVI.13 needs t>0; for t<0 convergence holds iff t<s<0.
285. 习题 LXXVI 第 14 题结论须假定 s\ne t；s=t 时被积函数恒为 0（x=1 处可去），对一切 s 收敛。
286. Ex. LXXVI.14 needs s\ne t; if s=t the integrand is identically 0 and converges for all s.

## ch08-04（exercises）

287. 第 1 题原书 a-\epsilon 应为 a+\epsilon（两处），解答按 a+\epsilon 写。
288. 第 13 题结论须假定 t>0；t<0 时收敛条件为 t<s<0，t=0 时恒发散。
289. 第 14 题结论须假定 s\ne t；s=t 时被积函数恒为 0，对一切 s 收敛。
290. 第 4 题原书未声明 0<a<A；第 4、6 个积分的判别以此为前提。

## ch08-05（translation）

291. §184 "v_n and w_n are always positive" 严格说应为非负（可为零），译文已加括注。

## ch08-06（translation）

292. LXXIX.2 原文 "if $\theta_n$ is a positive function of $n$ which tends steadily to zero" 中 $\theta_n$ 应为 $\phi_n$（下文级数与 §188 语境均如此），译文已改。
293. §193 原文 "absolutely at all points nearer to $O$ than $P$" 中 $P$ 应为 $P'$，译文已改。
294. LXXX.4 原文称实部虚部"都收敛但不绝对收敛，除非 $\theta$ 为 $\pi$ 的奇数倍"不确：$\theta$ 为 $\pi$ 的偶数倍时虚部恒为零（绝对收敛），$\theta$ 为奇数倍时虚部亦恒为零而实部发散；译文照译，解答中订正。
295. LXXIX.1 公式 (1) 末尾原文多出 "$\dots,$"，译文删去。

## ch08-06（exercises）

296. LXXX.4 原文绝对收敛性的表述漏掉 $\theta$ 为 $\pi$ 偶数倍时虚部恒为零的情形，且奇数倍时虚部亦为零；此处已订正。

## ch08-07（translation）

297. §194 源块开头有孤立的 \end{Remark}（注记始于上一分块），译文未保留该环境结束标记。
298. 习题 LXXXI 第6题提示中 \binom{m+m'}{k} 的 k 疑为 n 之误（the coefficient of z^n ... must reduce to binom{m+m'}{k}），译文照原样保留 k。
299. 第八章综合习题7的年份源文作 1989（MathTrip 1989），哈代原书不可能引1989年试题，疑为 1898 之误；译文照原样保留并在此注明。
300. 第八章综合习题28的提示原句不完整（If m+1 and m+2n+1 are positive.），译文照译为条件句。
301. 第八章综合习题9、22源文以 \DPtypo 标出订正（1/5→1/3、also→Also），译文采用订正后文本。

## ch08-07（exercises）

302. 原书提示中 \binom{m+m'}{k} 的 k 应为 n，本解答按 n 写。
303. 原书年份作 1989，疑为 1898 之误，见译文末注。
304. $\theta$ 为 $\pi$ 的整数倍时原书公式只给出一参数族； 此时特征根为二重根 $\pm1$，通解应为 $u_{n}=(A+Bn)(-1)^{kn}$（$\theta=k\pi$）。
305. §178 正文尖峰位置与底宽的下标错位一位（x=n 处底宽作 2/(n+1)^2）， 按图与本题结论，面积依次为 1/(n+1)^2（n=0,1,...）。
306. 原书第一组作 -1 与 1，按题面计算应为 -1/2 与 1/2 （the printed values -1, 1 are twice the correct values）。

## ch09-01（translation）

307. 习题 LXXXIV 第 3 题原文称 alpha 为任意有理数，但所给函数 sqrt{x}/(log log x) 仅当 alpha>0 时才比 sqrt{x}/(log x)^alpha 增长更快；alpha<=0 时结论不成立。译文照译，解答中注明。
308. 习题 LXXXIV 第 6 题第三个函数 x log log x/sqrt{x^2+1} 当 x->infty 时趋于 infinity 而非 0，与题面“趋于零的快慢”不合；译文照译，解答中指出。

## ch09-01（exercises）

309. LXXXIV.3 原文 alpha 为任意有理数，应为正有理数；alpha<=0 时所给函数不满足要求。
310. LXXXIV.6 第三个函数 x log log x/sqrt{x^2+1} 趋于 infinity，不趋于 0，与题面不合。

## ch09-02a（translation）

311. 习题 LXXXVI 第 1 题原书作 "by taking y=1 and n=6 ... 2.5<e<2.9"， 但 (1-1/6)^{-6}=(6/5)^6=46656/15625=2.985984>2.9，仅凭 n=6 的不等式 (4) 只能得到 2.5<e<2.986，不能得到上界 2.9；译文照译，解答册中已注明并补正。
312. §208 注记 (2) 中 "y^2\eta_2^n/n evidently tends to 0" 需先知 \eta_2^n 有界（例如由 -\log(1-y/n) 的估计），原书未明说，译文照译。
313. §209 陈述未写 x>0（不等式 (3) 在 §208 中只对 x>1 导出），译文照译。

## ch09-02a（exercises）

314. 习题 LXXXVI 第 1 题原书称取 y=1、n=6 由 §208 式 (4) 得 2.5<e<2.9，但 (6/5)^6=2.985984>2.9，n=6 只能给出 e<2.986； 上界 2.9 需改用较大的 n（如 n=10，(10/9)^10≈2.8680）。解答已注明并补正。
315. 习题 LXXXVI 第 2 题严格不等式在 n=1 时为等号，n>=2 时严格成立； 习题 LXXXV 第 2 题原书提示未处理 f 取零值的情形，解答已补。

## ch09-02b（translation）

316. Ex.16 原文称 e^x=1+x+x^2/2 有三个实根，实则只有 x=0 一个（三重接触）；译文照译，解答中纠正。
317. Ex.24 原文 cosh x>1 在 x=0 处不成立，应为 cosh x>=1，x!=0 时 >1；译文照译，解答中纠正。
318. Ex.27 公式在 x<0 时与 y>0 矛盾，应含 |tan x| 且导数带符号；译文照译，解答中纠正。

## ch09-02b（exercises）

319. Ex.16 原书称 e^x=1+x+x^2/2 有三个实根，实为唯一根 x=0（三重接触），解答已纠正。
320. Ex.24 原书 cosh x>1 在 x=0 处不成立，应为 >=1，解答已纠正。
321. Ex.27 公式仅 x>0 时成立，x<0 须用 |tan x| 且导数变号，解答已纠正。

## ch09-03（translation）

322. §211 second integral lower limit printed with a stray correction mark in the source (\DPtypo{}{a}); read as a. 译文作 a。
323. Ex. LXXXVIII.4 "\log\log x>0 requires x>e^e" should read "\log_3 x>0 requires x>e^e" (source \DPtypo correction). 译文已改正。
324. Ex. LXXXIX.2 "\log(a+nb" lacks closing parenthesis (source \DPtypo correction). 译文已补全。
325. Ex. LXXXIX.5 sum \sum(u_n/s_{n-1}) must start at n>=2 since s_0=0. 译文加译注。
326. Ex. LXXXIX.8 sum printed from n=0 with term -\log n, undefined at n=0; read as sum from n=1. 译文加译注。
327. §212 "e^{\theta x}<e^x" holds only for x>0; in general e^{\theta x}<=max(1,e^x). 译文加译注。
328. Ex. XC.6 duplicated "1+" in source (\DPtypo correction); read p/q=1+1+1/2!+... 译文已改正。
329. Ex. XC.13 "-x^n/2!" should be "-x^2/2!", and x>0 must be assumed. 译文已改正并加译注。

## ch09-03（exercises）

330. Ex. LXXXVIII.4: 10^{10^{10}} has 10^{10}+1 digits strictly (a 1 followed by 10^{10} zeros); the book's 10,000,000,000 is off by one. 解答中已注明，译文照译。
331. Ex. LXXXIX.8 sum printed from n=0 with -\log n undefined at n=0; solved as sum from n=1. 同译文译注。
332. Ex. XC.13 "-x^n/2!" should be "-x^2/2!" and x>0 is needed. 解答按改正后的题面求解。

## ch09-04a（translation）

333. §213 中 -1<x<0 的估计原书作 \xi^m/((m+1)(1-\xi))，积分 \int_0^\xi u^m du=\xi^{m+1}/(m+1)，故等号处指数应为 m+1；因 0<\xi<1，原不等式仍成立。译文照原文保留。
334. 习题 XCII.3 方括号提示中两处展开式原书用等号，实为截断展开（余项见提示）；译文照原文保留，解答中按近似式理解。

## ch09-04a（exercises）

335. §213 估计中 \xi^m 应为 \xi^{m+1}（见译文文件末尾注释）；本块解答未受影响。

## ch09-04b（translation）

336. 第7题 x=0 时两端同为0，严格不等式不成立，应加 x\ne0（或改为 \ge）。
337. 第9、11、37题原函数在 x=0 无定义；题面结论须按在 x=0 处连续延拓 （分别赋值为 e^{-1}、1/2、1/2）理解，否则第9题 e^{-1}、第37题 alpha=1/2 时无根。
338. 第16题极限符号有误：应为 +\frac12\log x 而非 -\frac12\log x （由题面提示的计算亦得正号；第17题亦依赖正号）。译文照原书，解答册更正。
339. 第35题遗漏 a>0 且 a\log a=b-a 时恰有一（二重）根的情形； a=0、b\le0 时无根亦未述。
340. 第38题遗漏 alpha=0（根 x=-2）与 alpha=a（一负根加 x=\sqrt2 处二重正根）两情形。
341. 第42题右端 a 应为 alpha（原书 alpha 与 a 混用）；译文照原书，解答册更正。
342. 第46题 a-1-\log a 与 a\log a-a+1 在 a=1 时为0，并非对一切 a>0 为正， 应为非负；且公式默认 a\ne b。
343. 第47题第一式右端少因子2：应为 \frac{2}{\sqrt{\beta^2-\alpha\gamma}}\log\{(\beta+\sqrt{\beta^2-\alpha\gamma})/\sqrt{\alpha\gamma}\}。 译文照原书，解答册更正。

## ch09-04b（exercises）

344. 原书第16题极限作 -\frac12\log x，符号有误，应为 +\frac12\log x。
345. 原书第42题右端 a 与 alpha 混用，a 应为 alpha。
346. 原书第47题第一式右端少因子2。

## ch10-01（translation）

347. §220 原文在以 ζ 为终点叙述时两处误写 Log z（"The value of Log z is thus defined..." 及 "...value of Log z resulting..."），应为 Log ζ；译文照译为 Log z 并在此注明。
348. 习题 XCIII.1 原文 "We supposed above that -π<θ<π" 中 θ 应为 φ （§221 设 -π<φ<π）；译文照译并在此注明。
349. 习题 XCIII.1 原文末句 "log(-z)+π i" 在源码中排作 $\log (-z) + \pi$ i， i 误排在公式外；译文改正为 $\log (-z) + \pi i$。
350. 习题 XCIII.2 原文称 Log z 任一值的虚部除原点外处处连续；严格说主值虚部 在负实轴上不连续，整个去心平面上不存在单值连续的辐角分支，详见解答册该题说明。

## ch10-01（exercises）

351. XCIII.2 原文 "The real and imaginary parts of any value of Log z are both continuous functions of x and y, except for x=0, y=0" 按字面理解不成立： 主值虚部在负实轴上跳跃 2π，去心平面上无单值连续辐角分支。解答按局部 分支的意义解释并说明理由。
352. XCIII.2 原文断言虚部除原点外处处连续，严格说不成立，见该题解答内注释。
353. XCIII.4 原文未排除 m=±1（此时方程完全成立），见该题解答附注。
354. XCIII.6 原文 "outside the region" 若含区域边界则等式可失效 （反例 a=0, b=i, z=-1），解答按闭区域之外理解并给出反例。

## ch10-02（translation）

355. 习题14中 x=p/(2q+1)、x=p/2q 及 \xi=p/(2q+1) 须理解为既约分数，否则结论不成立（如 x=2/6=1/3 亦可写成 p/2q 形式）；原书未明言。/ Ex.14: the fractions must be in lowest terms, unstated in the original.

## ch10-02（exercises）

356. 原书 p/(2q+1)、p/2q 须为既约分数，未明言（见译文末尾注释）。

## ch10-03（translation）

357. 习题 XCV 第 8 题原文称 arccos a 介于 0 与 pi/2 之间（"where arccos a lies between 0 and 1/2 pi"），当 a<0 时不成立，应为介于 0 与 pi 之间；译文照译，解答中已更正。
358. 习题 XCV 第 20 题原文称直线在实轴上方时 tan zeta 趋于 -i、下方时趋于 i（"to -i if the line lies above the real axis and to i if it lies below"），符号恰好相反：上方应趋于 +i，下方应趋于 -i（见第 3 题公式或 tan(i eta)=i tanh eta）；译文照译，解答中已更正。
359. §232 中 K/k 的论证在 sin Y=0 时分母商趋于 0 而失效，须改用 sin Y 的差商（此时 cos Y=+-1）；原文未作此区分。

## ch10-03（exercises）

360. 原书习题 XCV 第 8 题 arccos a 的范围误作 (0, pi/2)，应为 [0, pi]。
361. 原书习题 XCV 第 20 题 tan zeta 的极限符号写反：上方应为 +i，下方应为 -i。

## ch10-04（translation）

362. §234 原文 "when $\DPtypo{z|}{|z|} < 1$" 为底本排印标记，实指 |z|<1，译文已作 |z|<1。
363. §236 原文 "whose real and imaginary parts $\phi(t)$ and $\chi(t)$" 中 $\phi(t)$ 应为 $\psi(t)$（real part is psi, not phi），译文已按 $\psi(t)$ 译出。

## ch10-04（exercises）

364. 习题 XCVI 第 3 题原文 $|\sin z|<\frac65|z|$ 在 $z=0$ 时两边同为 0，严格不等号不成立，应加条件 $z\ne0$（或改作 $\leq$）。
365. 习题 XCVII 第 4 题第二式右端含 $\cot\theta$，在 $\sin\theta=0$ 时无定义；此时级数和为 0，右端应理解为极限 0。

## ch10-05（translation）

366. §237 原书 $\phi^{n}(0)/n!$ 应为 $\phi^{(n)}(0)/n!$（"phi^n(0)" for "phi^{(n)}(0)"），译文已改正。
367. §237 余项估计中分母 $(1-tr)^{n-m}$ 与 $(1-\theta r)^{n-m}$ 在 $m$ 为复数时字面上无意义（不等式两边须为实数），且第二个 $\theta$ 与 $z=r(\cos\theta+i\sin\theta)$ 中的 $\theta$ 重名；严格写法应取 $n-\Re m$ 并吸收因子 $e^{\pi|\Im m|}$，中值点另记为 $\theta_1$。译文照原书公式译出，解答册中给出修正估计。
368. 杂题 1 原书指数 $e^{(4k+1)\pi^{2}/8}$ 符号有误，应为 $e^{-(4k+1)\pi^{2}/8}$（"e^{(4k+1)\pi^2/8}" for "e^{-(4k+1)\pi^2/8}"）；译文照原书译出，解答册中注明并证明修正公式。
369. 杂题 38 原书积分分子印作 $d$（"\int_0^\infty \frac{d}{x^2-(\alpha+i\beta)^2}"），应为 $dx$；译文已改正。

## ch10-05（exercises）

370. 杂题 1 原书公式指数符号有误：应为 $e^{-(4k+1)\pi^{2}/8}$ 而非 $e^{+(4k+1)\pi^{2}/8}$；解答中已按正确公式证明。
371. 杂题 38 原书积分分子印作 $d$，应为 $dx$；译文与解答已改正。
372. §237 余项估计（译文照原书）在 $m$ 为复数时分母 $(1-tr)^{n-m}$ 字面上无意义；严格估计应为 $|(1+tz)^{m-n}|\le e^{\pi|\Im m|}(1-tr)^{\Re m-n}$，多出的常数因子可吸收进 $K$，结论 $R_n\to0$ 不变。原书第二个 $\theta$（中值点）与 $z$ 的辐角 $\theta$ 重名。

## appendix-01（translation）

373. 附录 I 第二个证明中原文作 |P(z)|<|P(z_0+A_k\zeta^k|+\tfrac12\mu\rho^k， 括号错位且缺右括号；译文已改正为 |P(z_0)+A_k\zeta^k|。 (In the second proof in Appendix I the source prints |P(z_0+A_k\zeta^k|; the parenthesis is misplaced and unclosed. Corrected to |P(z_0)+A_k\zeta^k|.)
374. 附录 I 大圆论证中系数记号由 \alpha_0,\dots,\alpha_n 突然改作 a_0,\dots,a_n，译文照原文保留这一记号转换。 (The coefficients switch notation from alpha_i to a_i in the large-circle argument; the translation preserves the switch.)
375. 附录 I 习题 5 未注明 \alpha\beta\ne0；若 \alpha=0 或 \beta=0， 题面所说的个数不成立。解答册中已注明并讨论。 (Ex. 5 of Appendix I does not state alpha*beta ne 0; without it the stated counts fail. See the solutions volume.)
376. 附录 II 例 (4) 原文作 \sum_1^\infty (-1)^n x^n/n=\log(1+x)， 符号有误：左端应为 -\log(1+x)，且 \sum_1^\infty (-1)^n/n=-\log2。 译文照原文保留，交换次序后两端仍相等这一论点不受影响。 (Example (4) of Appendix II prints sum (-1)^n x^n/n = log(1+x); the sign is wrong: it equals -log(1+x), and sum (-1)^n/n = -log 2. The point that the two orders agree is unaffected.)

## appendix-01（exercises）

377. 附录 I 习题 5 未注明 \alpha\beta\ne0，解答中已注明该假设 并说明 \alpha=0 或 \beta=0 时结论不成立。 (Ex. 5 does not state alpha*beta ne 0; the solution notes the assumption and the failure without it.)
378. 附录 I 习题 6 中 S(z) 在线段中点为零、辐角无定义， 增量符号取决于绕过中点的方向；解答中已说明应理解为绝对值。 (In Ex. 6, S(z) vanishes at the midpoint, so the sign of the increment depends on the side of detour; the solution reads it as absolute value.)

## appendix-02（translation）

379. 原书 (6) 式先在 y_1、y_2、y_1+y_2 属于闭区间 [-pi/2, pi/2] 时证明， 但端点处 tan 无定义；照原书区间记号（现代化记号）译出，未擅改。
380. The interval in the discussion of (6) is printed as the closed interval [-pi/2, pi/2], although tan is undefined at the endpoints; translated as printed.
