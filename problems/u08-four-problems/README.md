# 同一道题有哪些实质不同的证明？

[首页](../../README.md) · [其他问题](../README.md) · [文献](../../REFERENCES.md) · [原稿与审查对照](../../INDEX.md)

**重证与变式**　四道题有三套解答及补证。涉及等角直线、平移消去、轨道和抽牌分布。

## 证明与配读

- [B02　四道题目](B02.md)
- [B03　四题解答一　从操作寻找必要条件](B03.md)
- [B04　四题解答二　直接证明与分圆多项式附证](B04.md)
- [B05　第三组解答　等角直线与平移消去](B05.md)
- [B06　第三组解答　共同避碰与抽牌分布](B06.md)
- [B07　四题的解法比较与插值引理](B07.md)
- [B08　移动一个分圆因子的构造与四题文献](B08.md)

## 复核问题

先读 B02。B07 对比正交补、极点与有限差分，B08 单列分圆因子构造。核对哪些方法共用同一环上插值事实。

[复算范围](../../code/README.md) · [check02](../../original/code/check02.py) · [已记录的输出](../../original/code/results.txt)

## 对应条目

**U08**　题 A1。实六维中可用一个共同权重重建恒等算子的互异等角直线数恰为 $`\{6,7,16\}`$。比较符号和、模二行列式、正交补维数排除 9，以及交替型与显式符号向量构造 16。

[B03](B03.md) · [B04](B04.md) · [B05](B05.md) · [B07](B07.md) · [原稿 B03](../../original/papers/B03.md) · [原稿 B04](../../original/papers/B04.md) · [原稿 B05](../../original/papers/B05.md) · [原稿 B07](../../original/papers/B07.md) · [审查 §11](../../review/main.tex#L251)

**U09**　题 A2。对 $f(t)=(2\cos t-\cos(34t))/(5-4\cos(35t))$，在一周期内互异平移后总和恒零的项数恰为正的 $5a+7b$，$`a,b\ge0`$ 为整数。比较 Fourier 矩与有理函数极点分组、矩阵消元与核维数。附分圆多项式不可约性证明。

[B03](B03.md) · [B04](B04.md) · [B05](B05.md) · [B07](B07.md) · [原稿 B03](../../original/papers/B03.md) · [原稿 B04](../../original/papers/B04.md) · [原稿 B05](../../original/papers/B05.md) · [原稿 B07](../../original/papers/B07.md) · [审查 §11](../../review/main.tex#L251)

**U10**　题 B1。对给定正整数 $n$ 和整数时刻集 $T$，存在同一组初位 $`(x_j)_{0\le j\lt n}`$ 使每个 $t\in T$ 的 $j\mapsto x_j+tj\bmod n$ 均为排列，当且仅当对每个素数 $p\mid n$，$`T`$ 模 $p$ 至少漏掉一个余类。可行时能取 $x_j=bj$。题设七时刻 $0,1,2,3,5,6,11$ 的判据为 $\gcd(n,42)=1$。附插值与有限差分证明。

[B03](B03.md) · [B04](B04.md) · [B06](B06.md) · [B07](B07.md) · [原稿 B03](../../original/papers/B03.md) · [原稿 B04](../../original/papers/B04.md) · [原稿 B06](../../original/papers/B06.md) · [原稿 B07](../../original/papers/B07.md) · [审查 §11](../../review/main.tex#L253)

**U11**　题 B2。两组各 $n$ 张正整数牌，一组互异、一组有重数。独立均匀抽牌的和可与两份 $1,\ldots,n$ 的均匀和同分布，当且仅当 $n$ 有至少两个不同素因子。含混合进位、单独移动 $\Phi_{pq}$ 及素幂排除法。

[B03](B03.md) · [B04](B04.md) · [B06](B06.md) · [B08](B08.md) · [原稿 B03](../../original/papers/B03.md) · [原稿 B04](../../original/papers/B04.md) · [原稿 B06](../../original/papers/B06.md) · [原稿 B08](../../original/papers/B08.md) · [审查 §11](../../review/main.tex#L253)
