# which-n · 维度、性质与操作

**Abstract.** For which natural numbers does a mathematical property hold, and what can the resulting set reveal about the underlying structure and its operations? These notes study this inverse problem for roots of group elements, subgroups of finite index, and finite covers of flat manifolds. We compare three kinds of data: the admissible integers, the number of realizations at each integer, and the maps relating realizations at different integers.

[分篇原稿](original/papers) · [命题清单](original/00_FIRST_PASS.txt) · [参考文献](original/REFERENCES.md) · [独立审查报告](review/main.pdf) · [逐项审查索引](review/审查索引.md)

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

## 分篇目录

[原稿说明](original/README.txt) · [原稿附带程序](original/code) · [审查报告文献库](review/references.bib)

<details>
<summary>A · 操作、生成与可分辨性（3 篇）</summary>

- [A01 从数字能倒推什么？](original/papers/A01.md)
- [A02 一个起点究竟值几步？](original/papers/A02.md)
- [A03 从读数到选择与有限观察](original/papers/A03.md)

</details>

<details>
<summary>B · 有限问题、四道题及推广（11 篇）</summary>

- [B01 从成立集回到动作](original/papers/B01.md)
- [B02 四道题目](original/papers/B02.md)
- [B03 四题解答一 从操作寻找必要条件](original/papers/B03.md)
- [B04 四题解答二 直接证明与分圆多项式附证](original/papers/B04.md)
- [B05 第三组解答 等角直线与平移消去](original/papers/B05.md)
- [B06 第三组解答 共同避碰与抽牌分布](original/papers/B06.md)
- [B07 四题的解法比较与插值引理](original/papers/B07.md)
- [B08 移动一个分圆因子的构造与四题文献](original/papers/B08.md)
- [B09 同一套时刻，三种“能做到”](original/papers/B09.md)
- [B10 两个位置合起来才能看见的差异，能有多少处？](original/papers/B10.md)
- [B11 同样四个位置、同样三对，为什么一张图行，另一张不行？](original/papers/B11.md)

</details>

<details>
<summary>C · 普遍开根、图表与实现代价（11 篇）</summary>

- [C01 可重复次数 从成立集到普遍构造](original/papers/C01.md)
- [C02 同一条闭路的三张次数表](original/papers/C02.md)
- [C03 能不能指定究竟要用哪几条操作规则？](original/papers/C03.md)
- [C04 从成功集合反推最少需要几种素因子](original/papers/C04.md)
- [C05 把普遍推论放进一间固定维数的复向量空间](original/papers/C05.md)
- [C06 两种理论中，连“有哪些做法”都能一起保留吗？](original/papers/C06.md)
- [C07 任意有限的开根图表，都能从一条闭路读出来](original/papers/C07.md)
- [C08 继续取样 同一个 n，究竟在重复什么](original/papers/C08.md)
- [C09 用根的共轭类与中心化子秩分类带中心元的群](original/papers/C09.md)
- [C10 只给成立的自然数集，能反推出的最低代价](original/papers/C10.md)
- [C11 撤掉素数大小限制，恰好两个目标素因子就够](original/papers/C11.md)

</details>

<details>
<summary>D · 最小实现与子群计数反演（7 篇）</summary>

- [D01 知道全部可行次数以后，究竟还有几种最低代价实现？](original/papers/D01.md)
- [D02 固定极大次数的个数，最多能剩下多少种群？](original/papers/D02.md)
- [D03 给定每个指数的自由子群数，恰好有多少个群？](original/papers/D03.md)
- [D04 相同的自由子群计数，能隐藏多大的长期区别？](original/papers/D04.md)
- [D05 子群数已经不同，小型有限商仍可完全相同](original/papers/D05.md)
- [D06 从一串数恢复最优类型数，重新放回拓扑](original/papers/D06.md)
- [D07 计数反演的核查要点与文献边界](original/papers/D07.md)

</details>

<details>
<summary>E · 图积与虚自由群的子群增长（8 篇）</summary>

- [E01 弦图上有限群图积的子群增长](original/papers/E01.md)
- [E02 何时普通子群与自由子群增长相同？](original/papers/E02.md)
- [E03 从上极限到每个充分大的指数](original/papers/E03.md)
- [E04 一串自由子群数允许的全部增长系数](original/papers/E04.md)
- [E05 从全部作用到传递作用只损失多项式](original/papers/E05.md)
- [E06 对数增长的有理幂展开](original/papers/E06.md)
- [E07 两种从局部操作计算增长的办法](original/papers/E07.md)
- [E08 增长系数的相关文献与有限核对](original/papers/E08.md)

</details>

<details>
<summary>F · 覆盖、几何测量与精确渐近（9 篇）</summary>

- [F01 哪些次数的覆盖允许辛结构？](original/papers/F01.md)
- [F02 第几个方向才显出障碍？](original/papers/F02.md)
- [F03 上同调操作需要多宽的测试空间？](original/papers/F03.md)
- [F04 多少个平行复结构能读出乘积分解？](original/papers/F04.md)
- [F05 有限中心化子情形的精确子群渐近](original/papers/F05.md)
- [F06 局部固定点数据的格指数](original/papers/F06.md)
- [F07 预先指定辛覆盖的奇数次数及最小维数](original/papers/F07.md)
- [F08 同一张次数表的维数成本](original/papers/F08.md)
- [F09 覆盖、联合测量和渐近例子的核对范围](original/papers/F09.md)

</details>

<details>
<summary>G · 背景例题（1 篇）</summary>

- [G01 哪些自然数允许这件事发生？ 78 个例子](original/papers/G01.md)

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

| 文件 | 内容 |
| --- | --- |
| [Math_AI_Review.zip](downloads/Math_AI_Review.zip) | 原始稿件、命题索引、文献及附带程序，对应 `original/` |
| [FULL_TEXT.txt](downloads/FULL_TEXT.txt) | 同一批稿件的纯文本合订本 |
| [独立数学审查-源码与复核.zip](downloads/独立数学审查-源码与复核.zip) | 审查报告、逐项索引、LaTeX 源码、复核程序及输出，对应 `review/` |

[下载文件的 SHA-256 校验值](downloads/SHA256SUMS.txt) · [原始压缩包内部校验清单](original/SHA256SUMS.txt)
