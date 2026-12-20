# 一串自由子群数恰好对应多少个群？

[首页](../../README.md) · [其他问题](../README.md) · [文献](../../REFERENCES.md) · [原稿与审查对照](../../INDEX.md)

**反演问题 · 待查重**　同一整串自由子群计数可恰有指定个数的实现。分别比较普通子群数的首次分歧、增长率和有限商。Müller 相关论文的比对仍有缺口。

## 证明与配读

- [D03　给定每个指数的自由子群数，恰好有多少个群？](D03.md)
- [D04　相同的自由子群计数，能隐藏多大的长期区别？](D04.md)
- [D05　子群数已经不同，小型有限商仍可完全相同](D05.md)

配读与对照　[D07](../../notes/D07.md) · [E08](../../notes/E08.md) · [E01](../t19-chordal-graphs/E01.md)

## 复核问题

复核 D03 §4 是否排除了全部额外实现。移动素数的 D04 和同区间的 D05 使用不同假设。[D05 §4](D05.md) 补明，T17 中区分有限商的存在性可由 Bridson–Piwek 定理 B 推出。重点是次数和阶的定量界。

[复算范围](../../code/README.md) · [check07](../../original/code/check07.py) · [已记录的输出](../../original/code/results.txt)

## 对应条目

**T14**　给定 $t\ge1$ 及任意界 $B$，有一串逐项有限的 $f_n$ 在所有群中恰由 $t$ 个同构类型实现。它们的 $a_n$ 在 $n\le B$ 全同而整串两两不同。当 $t\ge2$ 时，在 $`B\lt N\lt r\lt q\lt p_1\lt \cdots\lt p_t\lt 2N`$ 的奇素数构造中（群的呈示见 T15），$`i\lt j`$ 的首次差异恰在 $p_i$。附从自由子群计数恢复群图数据及有限截断界。

[D03](D03.md) · [原稿 D03](../../original/papers/D03.md) · [审查 §8](../../review/main.tex#L183-L192)

**T15**　固定 $t\ge2$，奇素数 $`r\lt p_1\lt \dots\lt p_t`$ 同在某二倍区间，另取不同奇素数 $`q\gt r`$ 且 $q\not\equiv1\bmod r$。令 $Q_i$ 由阶为 $p_j,r,q$ 的 $y_j,u_j,z$ 生成（$`1\le j\le t`$），只加 $y_j$ 两两交换、各 $y_j$ 与 $u_j$ 交换、$`z`$ 与 $u_i$ 交换的关系。对 $Q_i$，$`\log a_n=((t-1)(1-1/r)+1-1/q-1/p_i)n\log n+O_{Q_i}(n)`$。

[D04](D04.md) · [原稿 D04](../../original/papers/D04.md) · [审查 §8](../../review/main.tex#L187-L194)

**T16**　固定 T15 中除 $q$ 外的参数，对充分大的允许素数 $q$，全部 $t$ 个实现在 $n=q$ 同时两两分开，此前相同。首次差异是最小自由指数 $L=rq\prod p_i$ 的固定正比例，增长系数差不随 $q$ 变化。

[D04](D04.md) · [原稿 D04](../../original/papers/D04.md) · [审查 §8](../../review/main.tex#L187-L194)

**T17**　在 T14 的 $`N\lt r\lt q\lt p_1\lt \cdots\lt p_t\lt 2N`$ 版本，对 $`i\lt j`$，能区别 $Q_i,Q_j$ 的抽象有限商的最小忠实作用次数至少 $2p_i$。附阶下界和区分商显式上界。比较商的存在性，忽略满射重数。

[D05](D05.md) · [原稿 D05](../../original/papers/D05.md) · [审查 §8](../../review/main.tex#L196)
