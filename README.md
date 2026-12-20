# which-n · 维度、性质与操作

**Abstract.** For which natural numbers does a mathematical property hold, and what can the resulting set reveal about the underlying structure and its operations? These notes study this inverse problem for roots of group elements, subgroups of finite index, and finite covers of flat manifolds. We compare three kinds of data: the admissible integers, the number of realizations at each integer, and the maps relating realizations at different integers.

[分篇原稿](original/papers) · [命题清单](original/00_FIRST_PASS.txt) · [参考文献](original/REFERENCES.md) · [独立审查报告](review/main.pdf) · [逐项审查索引](review/审查索引.md)

> **征求独立审读**　我们尤其希望同行核查以下两处论证，并提供相关文献线索。另见[后续研究与复算](research/README.md)。
>
> **[T20 · 虚自由群的子群增长判据](problems/t20-euler-equality/E02.md)**　§3 构造的顶点作用限制到每条边后，两端是否总是同构？
>
> **[T19 的推广 · 任意有限群图积](research/t19/graph-products.md)**　一般图的候选证明涉及 Baik–Petri–Raimbault 猜想 B。§4 所列的重建信息是否足以推出式 (6) 的计数上界？

## 研究问题

给定数学对象 $X$ 及依赖正整数 $n$ 的性质 $P$，记其**成立集**为

$$
\mathcal{S}_P(X)=\lbrace n\in\mathbb{Z}_{\ge 1}:P(X,n)\rbrace.
$$

固定 $P$，考察映射 $X\mapsto\mathcal{S}_P(X)$ 的像与纤维。哪些正整数集可以实现？给定一个可实现的集合，能否确定 $X$ 的同构类，或至少确定实现它所需的最小秩或最小维数？当成立集不足以区分两个对象时，还可以逐项记录解的个数，以及不同次数的解之间的相容关系。

例如，循环群 $C_6$ 与对称群 $S_3$ 的子群指数集均为 $\lbrace 1,2,3,6\rbrace$。两群的自由子群计数也完全相同：唯一的自由子群是平凡群，指数为 $6$。但 $C_6$ 只有一个指数为 $3$ 的子群，而 $S_3$ 有三个，分别由三个换位生成。这个例子说明，即使知道全部可行指数和每个指数处的自由子群数，也未必能恢复全部子群数。

## 代表性命题

以下编号沿用原稿。各项结论的假设、证明及文献归属见所链接的分篇正文。

### 一、根的共轭类与相容映射

设 $h\in Z(G)$。令 $R_n(G,h)$ 为方程 $w^n=h$ 的解在 $G$ 中的共轭类集合。若 $d\mid n$，取幂给出自然映射

$$
r_{n,d}:R_n(G,h)\longrightarrow R_d(G,h),\qquad [w]\longmapsto [w^{n/d}].
$$

[定理 8](original/papers/C07.md) 研究逆向实现：整除偏序上任一取值于有限集、仅有限多层非空且第一层为单点的反变函子，都可由这样的根类及取幂映射实现。具体地，可取一个维数至多为二的有限连通 CW 复形，其基本群 $G$ 无挠，其中一条嵌入圆代表无限阶中心元 $h$。

若进一步要求 $Q=G/\langle h\rangle$ 为有限生成虚自由群，[定理 9](original/papers/C09.md) 用根类图表和中心化子的第一 Betti 数分类带标记对 $(G,h)$。固定开根次数集后，[定理 10](original/papers/C10.md) 以 $Q$ 中最小指数自由子群的秩衡量实现代价，将代价最小化归结为加权最小生成树问题。[定理 18](original/papers/D06.md) 说明，在这类最优实现中，商群的自由子群计数可以恢复各层根类数，却未必能恢复层间映射。

### 二、子群计数与同构类型

记 $a_n(G)$ 为 $G$ 中指数恰为 $n$ 的子群数，记 $f_n(G)$ 为其中的自由子群数。两者均计实际子群，不按共轭合并。

[定理 14](original/papers/D03.md) 将上述有限群例子中的非唯一性推广到任意给定的重数。对任意正整数 $t$ 和 $B$，存在一个自由子群计数序列，在所有群中恰有 $t$ 个同构类实现它。这些群均为有限生成的无限虚自由群。它们的 $a_n$ 在 $n\le B$ 时逐项相同，但完整序列两两不同。[定理 15–16](original/papers/D04.md) 进一步比较首次分歧的位置与长期增长率。

### 三、虚自由群的子群增长

设 $G$ 为有限生成的无限虚自由群，定义

$$
\mu(G)=\limsup_{n\to\infty}\frac{\log a_n(G)}{n\log n},\qquad
\mu_f(G)=\limsup_{n\to\infty}\frac{\log f_n(G)}{n\log n},
$$

约定 $\log 0=-\infty$。自由子群的增长系数满足 $\mu_f(G)=-\chi(G)$，其中 $\chi(G)$ 是群的 Euler 示性数。[定理 20](original/papers/E02.md) 断言，等式 $\mu(G)=\mu_f(G)$ 成立当且仅当每个非单位有限阶元素的中心化子都是虚循环群。等价地，群 $G$ 不含任何同构于 $C_p\times F_2$ 的子群，其中 $p$ 为素数，而 $F_2$ 为秩二自由群。

[定理 19](original/papers/E01.md) 研究非完全弦图上的图积。当各顶点群均为非平凡有限群时，可在所有由互不相邻的团组成的诱导子图上最大化团权之和，从而求得增长系数。[定理 21](original/papers/E03.md)、[23](original/papers/E05.md) 和 [24](original/papers/E06.md) 依次讨论逐项增长、传递作用的计数误差及对数渐近展开。[定理 34](original/papers/F05.md) 在 $G$ 非虚循环且上述中心化子均为**有限群**的更强假设下，给出带显式常数的渐近等价式；其格指数计算见[配套引理](original/papers/F06.md)。

### 四、辛覆盖的次数与最小维数

设 $X$ 为闭连通平直流形。若 $X$ 存在一个连通的 $n$ 层覆盖，其覆盖空间上存在辛形式，就称 $n$ 为可行次数。记所有可行次数的集合为 $S(X)$。[定理 35](original/papers/F07.md) 给出一族实现：对任意有限正奇数集 $\mathcal{D}$，存在可定向的 $X$ 满足

$$
S(X)=2\mathbb{Z}_{\ge 1} \cup \bigcup_{d\in\mathcal{D}}d\mathbb{Z}_{\ge 1}.
$$

取奇素数 $p$ 和正整数 $e$，令 $\mathcal{D}=\lbrace p^e\rbrace$。[定理 36](original/papers/F07.md) 与[定理 37](original/papers/F08.md) 给出两种不同的维数代价。若线性完整群限定为二面体群，最低实维数为 $\varphi(p^e)+2$ 或 $\varphi(p^e)+4$；若不限制完整群，则最低实维数为 $\Theta(ep)$。固定 $p$ 时，前者随 $e$ 指数增长，后者仅线性增长。

## 原稿与审查范围

原稿共 50 篇，包括研究笔记、题解、证明附录与例表。[原始索引](original/index.json) 收录 37 条编号定理、2 条带字母编号的推论及 19 条其他主张。

[独立审查报告](review/main.pdf) 对 58 条主张作分组初审，并对部分证明作独立推导和有限复算。报告第 4 节的反例针对定理 34 **放宽假设后的命题**；第 5.1 节给出对定理 37 下界的补强。两者均属于审查意见，未并入原稿。各条的核查深度见[审查索引](review/审查索引.md)；审查不构成正式同行评议或发表优先权认定。

## 分篇目录与命题索引

下表按研究内容拟定题名，点击题名可读原稿。编号沿用[原稿索引](original/index.json)：T 表示定理及推论，U 表示其他主张。同一命题可见于多篇，破折号表示该篇未单独列入命题索引。

[原稿说明](original/README.txt) · [原稿附带程序](original/code) · [审查报告文献库](review/references.bib)

<details>
<summary>A · 代数与拓扑中的成立集、生成秩与可辨识性（3 篇）</summary>

| 篇号 | 研究题名 | 命题编号 |
| :--- | :--- | :--- |
| A01 | [不可约表示维数、有限覆盖次数与循环对称运算元数的实现](original/papers/A01.md) | U01、U02 |
| A02 | [闭包系统的生成秩与链长：交换公理及算子代数判据](original/papers/A02.md) | U03 |
| A03 | [半环同态、等变选择与有限观测的辨识限度](original/papers/A03.md) | U04、U05、U06 |

</details>

<details>
<summary>B · 有限构型、平移消去与群作用的轨道结构（11 篇）</summary>

| 篇号 | 研究题名 | 命题编号 |
| :--- | :--- | :--- |
| B01 | [成立集相同的数学问题：构造方法与必要条件的比较](original/papers/B01.md) | U07 |
| B02 | [等角直线、平移消去、轨道避碰与离散卷积四题](original/papers/B02.md) | — |
| B03 | [四题的构造与必要条件：谱分解、傅里叶分析及多项式方法](original/papers/B03.md) | U08、U09、U10、U11 |
| B04 | [四题的直接证明及分圆多项式不可约性的附证](original/papers/B04.md) | U08、U09、U10、U11 |
| B05 | [六维实等角紧框架的基数与周期函数的平移消去](original/papers/B05.md) | U08、U09 |
| B06 | [模环上的同步避碰与离散均匀分布的卷积分解](original/papers/B06.md) | U10、U11 |
| B07 | [四题证明方法的比较：交换环上的插值与有限差分](original/papers/B07.md) | U08、U09、U10 |
| B08 | [离散卷积分解的分圆因子构造与四题的文献对照](original/papers/B08.md) | U11 |
| B09 | [同步避碰问题的逐模解、相容解与整数解](original/papers/B09.md) | U12 |
| B10 | [有限群作用的单点轨道与双点轨道：轨道扩张的定量界](original/papers/B10.md) | U13 |
| B11 | [群作用的双点可分辨图与向上封闭可分辨族的实现](original/papers/B11.md) | U14 |

</details>

<details>
<summary>C · 普遍开根判据、根类图表与最小实现代价（11 篇）</summary>

| 篇号 | 研究题名 | 命题编号 |
| :--- | :--- | :--- |
| C01 | [幺半群与群中开根次数的普遍蕴涵判据](original/papers/C01.md) | T01 |
| C02 | [带基点闭路的逐点、同伦与同调开根次数集的同时实现](original/papers/C02.md) | T02 |
| C03 | [素数倍乘的单射性与开根蕴涵：向上封闭族的实现及图判据](original/papers/C03.md) | T03、T04、T04a |
| C04 | [大素数条件下的开根蕴涵：目标次数的素因子数最小化与冲突图染色](original/papers/C04.md) | T05、U15 |
| C05 | [开根蕴涵的复线性实现与最小环境维数](original/papers/C05.md) | T06 |
| C06 | [闭路与矩阵模型中联合解类的对应及重数反演](original/papers/C06.md) | T07 |
| C07 | [整除偏序上有限支撑根类图表的拓扑实现](original/papers/C07.md) | T08 |
| C08 | [重复分解与开根问题中的次数集、解类及降次映射](original/papers/C08.md) | U07 |
| C09 | [带标记无挠群的分类：根类图表与中心化子的第一 Betti 数](original/papers/C09.md) | T09 |
| C10 | [给定开根次数集的最小秩实现与加权最小生成树](original/papers/C10.md) | T10、T10a |
| C11 | [无素数大小限制时开根蕴涵的双素因子构造及其最优性](original/papers/C11.md) | T11 |

</details>

<details>
<summary>D · 带标记群的最优实现与子群计数反演（7 篇）</summary>

| 篇号 | 研究题名 | 命题编号 |
| :--- | :--- | :--- |
| D01 | [最优实现的同构类型计数：乘积公式与唯一性判据](original/papers/D01.md) | T12 |
| D02 | [固定整除极大元个数时最优实现类型数的精确上界](original/papers/D02.md) | T13 |
| D03 | [自由子群计数序列的逆问题：任意有限重数的实现](original/papers/D03.md) | T14 |
| D04 | [自由子群计数相同的群：普通子群计数的首次分歧与增长率](original/papers/D04.md) | T15、T16 |
| D05 | [区分非同构群的有限商：阶与忠实置换次数的界](original/papers/D05.md) | T17 |
| D06 | [自由子群计数的反演：根类数、最优实现类型数与带基点覆盖](original/papers/D06.md) | T18 |
| D07 | [最优实现与计数反演的证明修订及文献比较](original/papers/D07.md) | — |

</details>

<details>
<summary>E · 图积与虚自由群的子群增长系数及渐近展开（8 篇）</summary>

| 篇号 | 研究题名 | 命题编号 |
| :--- | :--- | :--- |
| E01 | [弦图上有限群图积的子群增长与互不相邻团的权重极值](original/papers/E01.md) | T19 |
| E02 | [普通子群与自由子群增长系数相等的中心化子判据](original/papers/E02.md) | T20 |
| E03 | [虚自由群的子群增长：逐项渐近式与增长系数极限的存在性](original/papers/E03.md) | T21 |
| E04 | [一族自由子群计数序列对应的普通子群增长系数谱](original/papers/E04.md) | T22 |
| E05 | [虚自由群的有限置换作用：传递作用占比的多项式下界](original/papers/E05.md) | T23 |
| E06 | [虚自由群的子群增长：对数渐近式中的有理幂项](original/papers/E06.md) | T24 |
| E07 | [有限循环群构成的群树与弦图图积的增长系数公式](original/papers/E07.md) | T25、T26、U16 |
| E08 | [子群增长系数的文献比较、替代证明与有限检验](original/papers/E08.md) | — |

</details>

<details>
<summary>F · 辛覆盖、几何反演与子群计数的精确渐近（9 篇）</summary>

F01、F02 与 F07、F08 研究平直流形的辛覆盖；F03、F04 研究拓扑与几何不变量的恢复；F05、F06 延续 E 组的虚自由群计数问题。

| 篇号 | 研究题名 | 命题编号 |
| :--- | :--- | :--- |
| F01 | [平直流形的辛覆盖：完整群为初等阿贝尔 2 群时的最小次数与计数](original/papers/F01.md) | T27、T28 |
| F02 | [中间覆盖的辛结构障碍、可行子群族与平行矩阵代数作用](original/papers/F02.md) | T29、T30、T31、U17 |
| F03 | [辨识模 2 稳定上同调运算所需的最小测试宽度](original/papers/F03.md) | T32 |
| F04 | [由平行复结构的 Gram 矩阵恢复 de Rham 因子的类型与维数](original/papers/F04.md) | T33、U18 |
| F05 | [虚自由群的子群计数：有限中心化子条件下的精确渐近式](original/papers/F05.md) | T34 |
| F06 | [有限群图中局部固定点计数的整除条件与格指数公式](original/papers/F06.md) | T34 |
| F07 | [辛覆盖奇数次数集的实现与二面体完整群下的最小维数](original/papers/F07.md) | T35、T36、U19 |
| F08 | [辛覆盖次数集的最小实现维数：不限制完整群的奇素数幂情形](original/papers/F08.md) | T37 |
| F09 | [辛覆盖与联合测量的有限检验及子群渐近公式的适用条件](original/papers/F09.md) | — |

</details>

<details>
<summary>G · 自然数成立集的经典实例与文献来源（1 篇）</summary>

| 篇号 | 研究题名 | 命题编号 |
| :--- | :--- | :--- |
| G01 | [代数、几何、拓扑与分析中的成立集：78 个例题及文献线索](original/papers/G01.md) | U07 |

</details>

## 计算复现与报告编译

`review/` 中的两份复核程序独立于原稿代码，仅依赖 Python 3.10 及以上版本的标准库。在仓库根目录执行以下命令，保留默认的断言检查：

```sh
python3 review/check_finite.py downloads/Math_AI_Review.zip downloads/FULL_TEXT.txt
python3 review/check_ratio.py
```

- [有限枚举](review/finite-results.txt) 覆盖若干指定参数下的单位根零和、生成树、群作用和表示重数问题。例如，定理 19 的五点检验只考察通过顶点群直积的作用，未穷举图积的全部作用。
- [渐近比值计算](review/ratio-results.txt) 以换位嵌入的合并自由积 $S_3\ast_{C_2}S_3$ 为例。小规模计算用精确分数交叉验证；大规模计算的截断估计不包含浮点舍入误差。数值结果不能代替极限证明。

<details>
<summary>编译独立审查报告（XeLaTeX 与 BibTeX）</summary>

[主稿](review/main.tex) 与[文献库](review/references.bib) 可在包含 `ctex` 和 Fandol 字体的 TeX 环境中编译。依赖及输出字段见[复核说明](review/README.txt)。

```sh
cd review
xelatex -halt-on-error main.tex
bibtex main
xelatex -halt-on-error main.tex
xelatex -halt-on-error main.tex
```

</details>

## 文件下载与校验

`original/` 中的稿件按 GitHub 的公式语法排版，保留送审原稿的行号。逐字节核对时，请使用 `Math_AI_Review.zip` 及其中的 `SHA256SUMS.txt`。

| 文件 | 内容 |
| --- | --- |
| [Math_AI_Review.zip](downloads/Math_AI_Review.zip) | 送审原件、命题索引、文献、附带程序及包内校验清单 |
| [FULL_TEXT.txt](downloads/FULL_TEXT.txt) | 同一批稿件的纯文本合订本 |
| [独立数学审查-源码与复核.zip](downloads/独立数学审查-源码与复核.zip) | 审查报告、逐项索引、LaTeX 源码、复核程序及输出，对应 `review/` |

[下载文件的 SHA-256 校验值](downloads/SHA256SUMS.txt) · [网页原稿的 SHA-256 校验值](original/SHA256SUMS.txt)
