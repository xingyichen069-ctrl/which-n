# 审查索引 · 58 个条目

[首页](README.md) · [按问题查找](problems/README.md) · [机器可读索引](index.json)

T 编号保持原稿顺序，带 a 的两项是推论。U 项包括未编号的命题、例子和多种解法。摘要仅帮助定位，定义和全部假设见相应原文。

## 编号定理与推论

### T01

将 $m/b$ 约为 $r_b/d_b$，$(d_b)_P$ 仅保留 $P$ 内素因子及重数。$P\vdash_B m$ 当且仅当 $1\in\sum_{b\in B}\mathbb N_0 r_b/(d_b)_P$。给出统一反例模型。一般群、无挠群的强迫集是各 $\operatorname{Div}(b)$ 之并，阿贝尔群为 $\operatorname{Div}(\operatorname{lcm}B)$。

[问题入口](problems/t01-root-implications/README.md) · [C01](problems/t01-root-implications/C01.md)

### T02

同一非常值带基点闭路的逐点、同伦、整数同调开根表 $E,D,A$ 可同时实现当且仅当 $E=\operatorname{Div}(r)\subseteq D\subseteq A$，$D,A$ 取约数封闭，$A$ 对有限非空最小公倍数封闭。可数二维以内 CW 复形足够，有限表可取有限复形且有最低维判据。

[问题入口](problems/t02-loop-roots/README.md) · [C02](problems/t02-loop-roots/C02.md)

### T03

给定有限规则素数集 $U$，可选同一个 $m$，仅变动 $B$ 实现 $2^U$ 上任意向上封闭的成功族。另有 $b/m$ 接近 2 的约束版本。

[问题入口](problems/t03-rule-cost/README.md) · [C03](problems/t03-rule-cost/C03.md)

### T04

固定 $m\ge2$，无 $b$ 被 $m$ 整除。规则素数超过 C03 的显式界时，$P\subseteq U$ 成功当且仅当一张标记图在 $P$ 上的诱导子图有某个分量的标签交为空。

[问题入口](problems/t03-rule-cost/README.md) · [C03](problems/t03-rule-cost/C03.md)

### T04a

在 T04 界下，空集和单点均失败时，成功对的图恰为可用 $\omega(m)$ 色着色的图。$\omega$ 计不同素因子。

[问题入口](problems/t03-rule-cost/README.md) · [C03](problems/t03-rule-cost/C03.md)

### T05

保持大素数限制，给定有成功集且单点均失败的向上封闭表。最少 $\omega(m)$ 等于对许可底图取极大连通失败集冲突图染色数的最小值。附最小目标数值。

[问题入口](problems/t03-rule-cost/README.md) · [C04](problems/t03-rule-cost/C04.md)

### T06

全部有限输入的普遍推断可在固定 $\operatorname{lcm}B$ 维的复空间用同构分块和中心元行列式实现。作用可随目标和规则变化。给定相应推断闭合的有限非空表 $S$ 时最小环境维数为 $\operatorname{lcm}S$。

[问题入口](problems/t01-root-implications/README.md) · [C05](problems/t01-root-implications/C05.md)

### T07

两种指定的闭路与矩阵模型中，给定 $b_i\ge2$，对非空有限次数集 $F$ 且 $1\notin F$，联合要求的解类都由 $\{i:\operatorname{lcm}F\mid b_i\}$ 索引，遗忘要求对应包含。单项类数可反演来源重数。附一般化失败例。

[问题入口](problems/t02-loop-roots/README.md) · [C06](problems/t02-loop-roots/C06.md)

### T08

每张有限支撑、各层有限、1 层单点的整除偏序反变集合图表，都能由有限至多二维 CW 复形中一条嵌入圆的根共轭类及降幂实现。基本群无挠，圆代表无限阶中心元。给出相容选择、同调表和共同代表的补充结论。

[问题入口](problems/t02-loop-roots/README.md) · [C07](problems/t02-loop-roots/C07.md)

### T09

分类核心与 Bridson–Piwek 重合。无挠群 $G$，无限阶中心元 $h$，$Q=G/\langle h\rangle$ 有限生成虚自由。根类图表与各点非负整数标记分类 $(G,h)$，标记由中心化子秩反演。附图表同构提升与两种秩最小化。

[问题入口](problems/t09-marked-groups/README.md) · [C09](problems/t09-marked-groups/C09.md)

### T10

T09 类内固定有限非空约数封闭表 $D$，令 $M$ 为整除极大元，$L=\operatorname{lcm}M$。以 $Q$ 中指数 $L$ 的自由子群秩为成本，最小值为 $1-\sum_{a\in M}L/a$ 加 $M$ 上权 $L/\gcd(a,b)$ 的最小生成树费用。所有最优实现均来自这样的树。

[问题入口](problems/t10-optimal-types/README.md) · [C10](problems/t10-optimal-types/C10.md)

### T10a

存在每次恰一类根的最低成本实现，当且仅当有一棵树使每个 $n\in D$ 在 $M$ 中的所有倍数诱导连通子树，等价于每棵最小费用树都满足。

[问题入口](problems/t10-optimal-types/README.md) · [C10](problems/t10-optimal-types/C10.md)

### T11

撤去素数大小限制，预定非空有限 $U$。同一目标仅需且至少需两个不同素因子即可逐表配 $B$，实现任意空集失败、有成功集的向上封闭族。另证图的含边判据在两素因子限制下最坏最小 $m$ 为 $\Theta(N\log N)$，此处位置素数可选。

[问题入口](problems/t03-rule-cost/README.md) · [C11](problems/t03-rule-cost/C11.md)

### T12

最优类数按 Kruskal 各合并层相乘。每层涉及 $k$ 个旧块，相关倍数在各块内的旧分量数为 $s_i$，该层因子为 $(1+\sum_i(s_i-1))^{k-2}\prod_i s_i$。附唯一性、每类对应的树数、三种同构计数的一致性和算法。

[问题入口](problems/t10-optimal-types/README.md) · [D01](problems/t10-optimal-types/D01.md)

### T13

固定 $|M|=m$，$\max A(M)=\lfloor m/2\rfloor!\lfloor(m-1)/2\rfloor!$。附实现、合并顺序的取等限制和匹配归纳。

[问题入口](problems/t10-optimal-types/README.md) · [D02](problems/t10-optimal-types/D02.md)

### T14

给定 $t\ge1$ 及任意界 $B$，有一串逐项有限的 $f_n$ 在所有群中恰由 $t$ 个同构类型实现。它们的 $a_n$ 在 $n\le B$ 全同而整串两两不同。当 $t\ge2$ 时，在 $B<N<r<q<p_1<\cdots<p_t<2N$ 的奇素数构造中（群的呈示见 T15），$i<j$ 的首次差异恰在 $p_i$。附从自由子群计数恢复群图数据及有限截断界。

[问题入口](problems/t14-counting-fibres/README.md) · [D03](problems/t14-counting-fibres/D03.md)

### T15

固定 $t\ge2$，奇素数 $r<p_1<\dots<p_t$ 同在某二倍区间，另取不同奇素数 $q>r$ 且 $q\not\equiv1\bmod r$。令 $Q_i$ 由阶为 $p_j,r,q$ 的 $y_j,u_j,z$ 生成（$1\le j\le t$），只加 $y_j$ 两两交换、各 $y_j$ 与 $u_j$ 交换、$z$ 与 $u_i$ 交换的关系。对 $Q_i$，$\log a_n=((t-1)(1-1/r)+1-1/q-1/p_i)n\log n+O_{Q_i}(n)$。

[问题入口](problems/t14-counting-fibres/README.md) · [D04](problems/t14-counting-fibres/D04.md)

### T16

固定 T15 中除 $q$ 外的参数，对充分大的允许素数 $q$，全部 $t$ 个实现在 $n=q$ 同时两两分开，此前相同。首次差异是最小自由指数 $L=rq\prod p_i$ 的固定正比例，增长系数差不随 $q$ 变化。

[问题入口](problems/t14-counting-fibres/README.md) · [D04](problems/t14-counting-fibres/D04.md)

### T17

在 T14 的 $N<r<q<p_1<\cdots<p_t<2N$ 版本，对 $i<j$，能区别 $Q_i,Q_j$ 的抽象有限商的最小忠实作用次数至少 $2p_i$。附阶下界和区分商显式上界。比较商的存在性，忽略满射重数。

[问题入口](problems/t14-counting-fibres/README.md) · [D05](problems/t14-counting-fibres/D05.md)

### T18

指定 $M$ 后，所有最小费用树的商群有相同的整串 $f_n$。可恢复 $M$ 和各次根类数。若每个极大元阶上的有限群必为循环群，则在所有群中恰有 $A(M)$ 个同构类实现。附带基点覆盖解释。

[问题入口](problems/t10-optimal-types/README.md) · [D06](problems/t10-optimal-types/D06.md)

### T19

弦图上顶点群为非平凡有限群。对诱导不交团的顶点子集最大化各团 $1-1/\prod_{v\in C}|F_v|$ 之和，得 $\gamma$。图积满足 $\log h_n=\gamma n\log n+O(n)$，图非完全时 $\log a_n=(\gamma-1)n\log n+O(n)$。

[问题入口](problems/t19-chordal-graphs/README.md) · [E01](problems/t19-chordal-graphs/E01.md)

### T20

无限有限生成虚自由群满足 $\mu=-\chi$ 当且仅当每个非单位挠元的中心化子都虚循环，等价于对任何素数 $p$ 都不含 $C_p\times F_2$，其中 $F_2$ 为二生成元自由群。附严格差的下界和传递作用极值公式。

[问题入口](problems/t20-euler-equality/README.md) · [E02](problems/t20-euler-equality/E02.md)

### T21

对每个无限有限生成虚自由群，所有充分大 $n$ 均有 $a_n>0$ 且 $\log a_n=\mu n\log n+O_G(n)$。不限制 $n$ 在某个等差数列。

[问题入口](problems/t21-all-indices/README.md) · [E03](problems/t21-all-indices/E03.md)

### T22

$b\ge3$ 个 $V_4$ 沿路径以二阶边群相连，另自由积 $s\ge0$ 个二阶群。固定所得整串 $f_n$ 后，所有群中可能的 $\mu$ 恰为 $(b-2+2s+j)/4$，$0\le j\le b-2$ 为整数。每个值有代表在 $a_3$ 即可区分。

[问题入口](problems/t22-growth-spectrum/README.md) · [E04](problems/t22-growth-spectrum/E04.md)

### T23

非虚循环、有限生成虚自由群满足 $\log a_n=\log H_n+O_G(\log n)$，且局部作用类型多面体上的极值给出同一精度的公式。随机作用以趋一概率有大小 $>n-J_G$ 的轨道。附虚循环边界。

[问题入口](problems/t21-all-indices/README.md) · [E05](problems/t21-all-indices/E05.md)

### T24

无限有限生成虚自由群有 $\log a_n=\mu\log(n!)+n\log A+\sum_r b_r n^r+O_G(\log n)$，有限个 $0<r<1$ 为有理数，$A>0,b_r$ 为实代数数。论证涉及半代数选择、驻点方程与 Puiseux 展开。

[问题入口](problems/t21-all-indices/README.md) · [E06](problems/t21-all-indices/E06.md)

### T25

在有限树上各顶点群均为有限循环群，且该群图的基本群无限时，$\mu+1$ 由两两顶点不交的有效候选子树的最大总权重给出。有效性由边像阶和局部互素条件递推。

[问题入口](problems/t25-local-formulas/README.md) · [E07](problems/t25-local-formulas/E07.md)

### T26

弦图允许非平凡有限顶点群及有限生成的无限顶点群，后者在所有充分大的 $n$ 满足 $\log a_n=\mu_v n\log n+O(n)$，$\mu_v\ge0$。在无限顶点取独立集，删去其闭邻域，对剩余有限顶点用 T19 求权重并加上选中点的 $1+\mu_v$。最大值给出 $\log h_n$ 的主系数，图积无限时减一给出 $\log a_n$ 的主系数。

[问题入口](problems/t25-local-formulas/README.md) · [E07](problems/t25-local-formulas/E07.md)

### T27

将 $2m$ 个符号配对，取各对之和所张成空间的最小维数 $d$。则 $S(X)=2^d\mathbb N_{>0}$，最小次数的辛覆盖与取到最小值的不同子空间一一对应。

[问题入口](problems/t27-flat-covers/README.md) · [F01](problems/t27-flat-covers/F01.md)

### T28

可定向时 $d\le m-1$，各值均能实现。等号等价于没有非空真偶数指标子集的符号和为零。取等时完整群秩为 $2m-2$，最小次数辛覆盖恰有 $(2m-1)!!$ 张。

[问题入口](problems/t27-flat-covers/README.md) · [F01](problems/t27-flat-covers/F01.md)

### T29

存在不可行子群时，首次失败秩 $k$ 等于 $\sum_i\alpha_i^{\otimes j}$ 首个非零阶。该阶张量交错，由秩 $k$ 的成败表恢复。实维数 $N\ge2^k$，有等号分类及实现。

[问题入口](problems/t27-flat-covers/README.md) · [F02](problems/t27-flat-covers/F02.md)

### T30

对坐标子群，任给含空面的向下封闭族，都可恰为中间覆盖允许辛结构的表。附可定向性条件。

[问题入口](problems/t27-flat-covers/README.md) · [F02](problems/t27-flat-covers/F02.md)

### T31

在切丛上平行、含幺且保伴随地作用的实全矩阵代数的最大阶数为限制符号重数的最大公因数。总维数可变时，在非空坐标子群预定这些最大阶数 $g_S$ 的充要条件为 $S\subseteq U\Rightarrow g_U\mid g_S$。

[问题入口](problems/t27-flat-covers/README.md) · [F02](problems/t27-flat-covers/F02.md)

### T32

$n\ge r\ge3$，$\theta$ 为模 2 次数 $r$ 的稳定上同调运算。取 $\theta:K(\mathbb F_2,n+1)\to K(\mathbb F_2,n+1+r)$ 的同伦纤维。有限带基点 CW 测试空间以约化上同调跨度计宽，恢复 $\theta$ 只看逐对象映射类数所需最小宽度为 $r$，还看预合成的像大小则为 $\lfloor r/2\rfloor$。更窄时给出整个函子自然同构的反例。

[问题入口](problems/t32-test-width/README.md) · [F03](problems/t32-test-width/F03.md)

### T33

紧致单连通、具有平行正交复结构的同维黎曼流形。用 $k$ 个这类结构可能产生的全部归一化迹 Gram 矩阵，恢复不可约 de Rham 因子的复型或四元数型及其实维数多重集。最坏所需 $k=\Theta(\sqrt{n/\log n})$。附在复型总维数相同时的包含与细分判据。

[问题入口](problems/t33-parallel-structures/README.md) · [F04](problems/t33-parallel-structures/F04.md)

### T34

待专项复审。有限生成、非虚循环的虚自由群，且每个非单位挠元的中心化子有限。对有限群图表示，$a_n\sim nH_n(G)\sim n\prod_v H_n(A_v)/\prod_e H_n(E_e)$，无向边各一次。随机作用不传递概率等价于 $n^{-\mu}$。附常数项、格指数证明与渐近等价类有限性。

[问题入口](problems/t34-exact-asymptotics/README.md) · [F05](problems/t34-exact-asymptotics/F05.md) · [F06](problems/t34-exact-asymptotics/F06.md)

### T35

任给有限正奇数清单 $\mathcal D$，有可定向闭平直流形使 $S(X)=2\mathbb N_{>0}\cup\bigcup_{d\in\mathcal D}d\mathbb N_{>0}$。含空清单及含 1 的情形。

[问题入口](problems/t35-odd-covers/README.md) · [F07](problems/t35-odd-covers/F07.md)

### T36

将 T35 清单约为非空整除反链且不含 1，置 $M=\operatorname{lcm}\mathcal D$。对 $M$ 的每个极大不在表中之约数 $b$，令 $q_b=\prod_{p\mid M:v_p(b)<v_p(M)}p^{v_p(b)+1}$，$F=\sum_b\varphi(q_b)$。二面体完整群下最小实维为 $F+2$ 或 $F+4$，分别对应 $F\bmod4=2,0$。含旋转阶为偶数的扩展。

[问题入口](problems/t35-odd-covers/README.md) · [F07](problems/t35-odd-covers/F07.md)

### T37

$S(X)=2\mathbb N_{>0}\cup p^e\mathbb N_{>0}$，$p$ 为奇素数，$e\ge1$。不限制完整群时最低实维数 $D(p,e)$ 满足 $e(p-1)^2/p\le D(p,e)\le ep+O(e)$，一致为 $\Theta(ep)$。与 T36 的 $\varphi(p^e)+O(1)$ 对比。附带奇偶修正的显式上界。

[问题入口](problems/t35-odd-covers/README.md) · [F08](problems/t35-odd-covers/F08.md)

## 补充材料与多种解法

### U01

给定有限非空正整数集 $D$。有限维复代数的不可约含幺表示维数集可恰为任意 $D$。连通 CW 复形的连通有限覆盖次数集可恰为 $D$，当且仅当某个阶为 $\max D$ 的有限群的全体子群指数构成 $D$。

[问题入口](problems/u01-operations/README.md) · [A01](problems/u01-operations/A01.md)

### U02

对拓扑空间 $X$，令 $C(X)$ 记录有连续幂等、循环对称 $n$ 元操作的元数。$mn\in C(X)$ 当且仅当 $m,n\in C(X)$。任给素数集 $P$，可用圆的逆极限使 $C(X)$ 恰为全体素因子均在 $P$ 中的正整数。

[问题入口](problems/u01-operations/README.md) · [A01](problems/u01-operations/A01.md)

### U03

对有限高度闭包算子，生成全体所需最少起点数等于最长严格闭集链长，当且仅当闭包满足交换公理。对非零有限维实空间 $V$ 及含幺实算子代数 $A$，在 $V^2$ 上用加法和同步 $A$ 作用，这个等式等价于 $A$ 为除环。另给非线性反例。

[问题入口](problems/u01-operations/README.md) · [A02](problems/u01-operations/A02.md)

### U04

要求一个非负实读数保加、保乘、保单位。由 $T^2=I+T$ 的二端口矩阵生成的半环强制黄金比例，扩大可用矩阵后可无此读数。另证均匀二元线性状态中 $n$ 个公平且两两独立的读数允许维数恰为 $\lceil\log_2(n+1)\rceil$ 到 $n$。

[问题入口](problems/u01-operations/README.md) · [A03](problems/u01-operations/A03.md)

### U05

同一约数表下，圆值函数有从二、三次根合成六次根的自然公式。六元集上的等长循环置换不总有与重命名相容的选择。给出 $S_3$ 反例和有限群作用下以各子群固定点判定等变选择的充要条件。

[问题入口](problems/u01-operations/README.md) · [A03](problems/u01-operations/A03.md)

### U06

对两套行为集 $\mathcal A,\mathcal B\subseteq Y^X$，若值域 $Y$ 离散，则全部有限限制的记录相同当且仅当在乘积拓扑中的闭包相同，行为集本身仍可不同。附非离散反例、同基数子集的分辨性差异，以及可消去交换合并下一个单位强制唯一整数分解的充分条件。

[问题入口](problems/u01-operations/README.md) · [A03](problems/u01-operations/A03.md)

### U07

比较相同成立集的不同理由。含偶维球面的自由循环作用、Lucas 数位法、置换开根、多种分解中的重数反演与相邻反例。G01 的 78 行是背景题库，部分仅给出处或线索。

[问题入口](problems/u07-examples/README.md) · [B01](problems/u07-examples/B01.md) · [C08](problems/u07-examples/C08.md) · [G01](problems/u07-examples/G01.md)

### U08

题 A1。实六维中可用一个共同权重重建恒等算子的互异等角直线数恰为 $\{6,7,16\}$。比较符号和、模二行列式、正交补维数排除 9，以及交替型与显式符号向量构造 16。

[问题入口](problems/u08-four-problems/README.md) · [B03](problems/u08-four-problems/B03.md) · [B04](problems/u08-four-problems/B04.md) · [B05](problems/u08-four-problems/B05.md) · [B07](problems/u08-four-problems/B07.md)

### U09

题 A2。对 $f(t)=(2\cos t-\cos(34t))/(5-4\cos(35t))$，在一周期内互异平移后总和恒零的项数恰为正的 $5a+7b$，$a,b\ge0$ 为整数。比较 Fourier 矩与有理函数极点分组、矩阵消元与核维数。附分圆多项式不可约性证明。

[问题入口](problems/u08-four-problems/README.md) · [B03](problems/u08-four-problems/B03.md) · [B04](problems/u08-four-problems/B04.md) · [B05](problems/u08-four-problems/B05.md) · [B07](problems/u08-four-problems/B07.md)

### U10

题 B1。对给定正整数 $n$ 和整数时刻集 $T$，存在同一组初位 $(x_j)_{0\le j<n}$ 使每个 $t\in T$ 的 $j\mapsto x_j+tj\bmod n$ 均为排列，当且仅当对每个素数 $p\mid n$，$T$ 模 $p$ 至少漏掉一个余类。可行时能取 $x_j=bj$。题设七时刻 $0,1,2,3,5,6,11$ 的判据为 $\gcd(n,42)=1$。附插值与有限差分证明。

[问题入口](problems/u08-four-problems/README.md) · [B03](problems/u08-four-problems/B03.md) · [B04](problems/u08-four-problems/B04.md) · [B06](problems/u08-four-problems/B06.md) · [B07](problems/u08-four-problems/B07.md)

### U11

题 B2。两组各 $n$ 张正整数牌，一组互异、一组有重数。独立均匀抽牌的和可与两份 $1,\ldots,n$ 的均匀和同分布，当且仅当 $n$ 有至少两个不同素因子。含混合进位、单独移动 $\Phi_{pq}$ 及素幂排除法。

[问题入口](problems/u08-four-problems/README.md) · [B03](problems/u08-four-problems/B03.md) · [B04](problems/u08-four-problems/B04.md) · [B06](problems/u08-four-problems/B06.md) · [B08](problems/u08-four-problems/B08.md)

### U12

任意非空有限排除素集 $P$ 最少用 $\max P$ 个时刻实现，亦有无限构造。对非空整数时刻集，所有长度共用一张普通整数初位表当且仅当是单点或 $\{a,a+2\}$。两组问题的逐模线性解与约化图甚至可同构，而整数表的存在性不同。

[问题入口](problems/u12-orbits/README.md) · [B09](problems/u12-orbits/B09.md)

### U13

在素数 $p$ 与有限群 $H\le G$ 的同步作用中，单点轨道相同且大小 $p^{k_i}$，$[G:H]=p^a$，每对轨道至少扩大 $p^b$ 倍，$1\le b\le a$。必有 $\sum_i p^{-(a-b+1)k_i}\le1$。当 $b=1$ 或所有 $k_i$ 都是同一 $L\ge a$ 的正倍数时充分。若等长 $k=b\le a$，最多 $p^a$ 个位置，能严格改进该界。

[问题入口](problems/u12-orbits/README.md) · [B10](problems/u12-orbits/B10.md)

### U14

一比特且指数 2 时，单点不可分而两点可分的图恰是不交完全二部图加孤点。去掉各点容量限制可实现任意图，可在有限位置集上指定任意不含单点与空集的向上封闭可分族。

[问题入口](problems/u12-orbits/README.md) · [B11](problems/u12-orbits/B11.md)

### U15

门槛 $|P|\ge k$，$r=k-1$ 固定时，最低成本为 $\binom Nr-N(2^{r-1}-1)/r+O_k(1)$。含取等情形、余数修正与有限搜索。另查最小点割计数的关系。

[问题入口](problems/t03-rule-cost/README.md) · [C04](problems/t03-rule-cost/C04.md)

### U16

非完全弦图上非平凡有限顶点群的图积有 $\mu=-\chi$，当且仅当每一分量是团、缺一边且缺边两端阶均为 2 的团、或全部顶点阶为 2 的路径。另有代入图积的推论。

[问题入口](problems/t25-local-formulas/README.md) · [E07](problems/t25-local-formulas/E07.md)

### U17

若保留全部子群且零子群允许，则对极大允许、极小禁止子群的每个限制符号分别要求偶、奇重数。此二元线性方程组可解当且仅当该向下封闭表可实现。

[问题入口](problems/t27-flat-covers/README.md) · [F02](problems/t27-flat-covers/F02.md)

### U18

单位割距离表的最坏最小支撑为 $\Theta(k^2\log k)$，同阶下界可要求整数分解唯一。另有矩阵测量引理和纯四元数型的细分论证。

[问题入口](problems/t33-parallel-structures/README.md) · [独立证明](problems/t33-parallel-structures/cuts.md) · [F04](problems/t33-parallel-structures/F04.md)

### U19

给出八维例子，本身无辛结构而每张连通有限覆盖的第一 Betti 数均偶。另有奇生成元 27 的十六维非二面体实现，二面体下最少二十维。

[问题入口](problems/t35-odd-covers/README.md) · [F07](problems/t35-odd-covers/F07.md)
