# 从增长系数到算术格总数的次项

2026-12-20　T20 后续推导，供复审。依赖 [前稿 §3–4](lattice-growth.md)、[T23 §1–2](../../problems/t21-all-indices/E05.md)、[T24 的变分分析](../../problems/t21-all-indices/E06.md) 和 [Eisenmann 定理 1.3](https://ems.press/content/serial-article-files/32030#page=2)。另页给出[两个域的精确式](local-fields.md)。优先权待查。

令 $`K/\mathbb Q_p`$ 为有限扩张，剩余域阶 $`q`$，$`H=\mathrm{PSL}_2(K)`$，$`J=\mathrm{PGL}_2(K)`$，$`a=q-1`$。顶点稳定子的体积为 1。$`AL_H(x)`$ 按 $`H`$ 共轭数余体积不超过 $`x`$ 的算术格，沿用 [Eisenmann §7](https://ems.press/content/serial-article-files/32030#page=23) 的定义。全篇用自然对数。

**结论。** 存在正实代数数 $`B_K`$、有限集 $`R_K\subset(0,1)\cap\mathbb Q`$ 和非零实代数数 $`d_r`$，使得

```math
\log AL_H(x)=a x\log x+(\log B_K-a)x+\sum_{r\in R_K}d_rx^r+O_K(\log x).
\tag{1}
```

若有分数幂，最高次的系数为正。还有一个固定算术格 $`\Lambda_*`$，只数其有限指数子群所代表的 $`H`$ 共轭类，至多损失总数的一个多项式因子。没有断言该格唯一，或一般域上一定要取最小余体积。下文给出取最大值的公式，未给出一般 $`K`$ 上有效列出所有候选格的算法。

## 1. 把无限多个上群缩到固定有限个

前稿的三项输入如下。

1. 每个格 $`\Lambda\le H`$ 的余体积 $`y`$ 是有理数，$`y\ge 1/M_K`$，$`-\chi(\Lambda)=ay\gt 0`$。由 T20 的充分方向，$`\mu(\Lambda)=ay`$。证明用射影直线上挠元的固定点，允许有 $`p`$ 阶元。
2. 统一上界为 $`\sum_{j\le n}a_j(\Lambda)\le(C_Kn)^{ayn}`$，可使 $`C_K\ge1`$。统一性来自树上有限稳定子的阶有共同上界。
3. 每个被计的格都含于某个极大算术格 $`M\le J`$ 与 $`H`$ 的交 $`\Lambda`$。令 $`d=[J:H]`$，在 $`J`$ 上延拓测度。则
```math
\mathop{\mathrm{covol}}\nolimits_J M=dy/[M:\Lambda]\le dy .
```
原格余体积至多 $`x`$ 时，$`y\le x`$。由 Eisenmann 定理 1.3，所需 $`M`$ 的 $`J`$ 共轭类数最多 $`\exp(O_K(\log^2 x))`$。每类至多给出 $`d`$ 个 $`H`$ 共轭类。该外部输入用于特征零的 $`J`$，无原文定理 1.1 的单位根条件。

前稿中固定自由算术格的存在也可直接按 §7 的定义处理。取相应四元数代数的 $`S`$ 阶单位群的射影像，与 $`H`$ 取交，再取无挠有限指数子群。若用范数一群，射影单位群对它的商由约化范数嵌入有限群 $`R_S^\times/(R_S^\times)^2`$。前稿短元素对的论证给某个 $`D_K`$ 及下界 $`\log AL_H(x)\ge ax\log x-D_Kx`$。

一个 $`\Lambda`$ 的贡献至多为
```math
\exp\lbrace ax\log x+ax\log(C_K/y)\rbrace .
```
故固定任意 $`b\gt 0`$，只要 $`Y`$ 足够大，所有 $`y\gt Y`$ 的候选加起来也不超过 $`e^{-bx}AL_H(x)`$。$`y\le Y`$ 时由第三项可知候选只有固定有限多个，记其代表集为 $`\mathcal L`$。可以另增有限个指定算术格。这里需要 $`Y`$ 与 $`x`$ 无关。

## 2. 固定格的两种计数

固定 $`\Lambda`$，允许挠元。置 $`N=\lfloor x/y\rfloor`$，$`H_n(\Lambda)=|\mathop{\mathrm{Hom}}\nolimits(\Lambda,S_n)|/n!`$。用 T23 §1 的相容表多面体 $`P`$，各局部轨道重数除以点数记 $`w_i`$，轨道自同构阶为 $`u_i`$，边号 $`\sigma_i=1`$，顶点号 $`-1`$。令
```math
L=\sum_i\sigma_i w_i,\quad c=\sum_i\sigma_i w_i(\log(w_i u_i)-1),
\quad g(t)=\max_P(L\log t+c),\quad W(t)=tg(t).
```

记 $`A(\Lambda,x)`$ 为 $`\Lambda`$ 的指数至多 $`N`$ 的子群在 $`H`$ 中代表的不同共轭类数。则
```math
\log A(\Lambda,x)=W(N)+O_\Lambda(\log N).
\tag{2}
```

先按实际子群计。T23 §1 的整表取整给 $`\log H_n=W(n)+O(\log n)`$。因 $`\max L=ay\gt 0`$，$`W`$ 最终递增，故 $`a_n\le nH_n`$ 足以给出总和的上界。下界只要 T23 §2 的大轨道估计，某个有界的 $`j\ge0`$ 有 $`\log a_{N-j}\ge W(N)-O(\log N)`$。因此这里无需把 $`N-j`$ 补成 $`N`$，也无需换边构造。

再处理 $`H`$ 共轭。取 $`\Lambda`$ 中固定的有限指数非阿贝尔自由子群 $`F`$。指数 $`n`$ 的 $`D\le\Lambda`$ 满足 $`[F:F\cap D]\le n`$。由前稿 §4 的球计数，$`F\cap D`$ 内有自由词长 $`O_\Lambda(\log(n+1))`$ 的不交换元素对。若 $`gDg^{-1}\le\Lambda`$，可左乘 $`\Lambda`$ 的元素令 $`g`$ 落在固定紧集。像对的树位移均为 $`O_\Lambda(\log(n+1))`$。每个顶点稳定子有限，树球大小至多指数，故像对只有多项式种。两个双曲元不交换，轴端点的并至少三点，像对唯一确定这个射影变换。恢复左乘至多再乘 $`n`$。这证明每类至多合并多项式个子群，得到 (2)。

## 3. 哪些系数胜出

由 T24 §1–3 对 $`W`$ 的分析，存在正实代数数 $`A_\Lambda`$ 及有限个实代数系数 $`b_{\Lambda,r}`$，其中 $`0\lt r\lt 1`$ 为有理数，满足
```math
W(N)=ay(N\log N-N)+N\log A_\Lambda+\sum_r b_{\Lambda,r}N^r+O_\Lambda(1),
\qquad \log A_\Lambda=ay+\max_{L=ay}c .
```
此处直接用连续函数的展开。若只要线性项，紧性已给 $`g(t)-ay\log t\to\max_{L=ay}c`$。代 $`N=x/y+O(1)`$，取整只损失 $`O(\log x)`$。把缺失的幂系数记为零，在 $`\mathcal L`$ 上按以下次序取字典序最大
```math
\left(\log(A_\Lambda^{1/y}/y^a),\quad
(b_{\Lambda,r}/y^r)_{r\ \text{从大到小}}\right).
```
任取一个获胜者作 $`\Lambda_*`$。有限族并集的大小在最大单项与各项之和之间。即使类有重叠，取对数也只差 $`O_K(1)`$。连同第一节的尾界，得 (1)，其中 $`B_K=A_{\Lambda_*}^{1/y_*}/y_*^a`$。$`y`$ 有理保证代数性。若两格的线性项不同，较小者的贡献至多是较大者的 $`e^{-c x}`$ 倍，某个 $`c\gt 0`$。

**与早先工作的关系。** [Eisenmann 定理 1.1 与紧接的说明](https://ems.press/content/serial-article-files/32030#page=2)给特定域的首项极限并预期可去掉限制。这里的增量分三层。T20 供应一般域的统一估计，余体积造成的 $`-ax\log y`$ 使固定有限族足够，局部表优化再给出更细的项。即便放下 T24 的代数曲线部分，前两节与线性项仍可单独复核。
