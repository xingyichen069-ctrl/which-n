# 弦图怎样决定有限群图积的增长？

[首页](../../README.md) · [其他问题](../README.md) · [文献](../../REFERENCES.md) · [原稿与审查对照](../../INDEX.md)

**首要审读 · 原创性候选**　Baik–Petri–Raimbault 已提出二阶顶点群的优化量、猜想及一般下界。这里的主张针对弦图，并允许任意非平凡有限顶点群，给出对数主项及线性误差。

## 一般图的推广

[一般图候选证明](../../research/t19/graph-products.md)尝试去掉弦图假设，给出对数误差 $O(n\log\log(n+3))$。全二阶非完全图情形对应 [Baik–Petri–Raimbault 猜想 B](https://arxiv.org/pdf/1805.03893#page=5)。请重点核对 §4 的标号恢复和 §5 的删点归纳。[原稿审查](../../review/main.tex#L70)仅涉及下方的弦图版。

[线性余项的条件](../../research/t19/linear-error.md) · [受限块解码](../../research/code/decode.py) · [后续稿目录](../../research/README.md)

## 证明与配读

- [E01　弦图上有限群图积的子群增长](E01.md)

配读与对照　[E08](../../notes/E08.md)

## 复核问题

读 E01 §3 的式 (1)、(2)，核对单条交边为何能同时抵消两端，再检查 §4 对临界权重 1 的单独处理。四圈显示删边法会丢失目标值。此处的交袋补偿只用于弦图。[审查复算](../../review/finite-results.txt)覆盖五点的 822 张有标号弦图与 $S_3\times C_2^4$ 的 1,362 个子群，仅检验经该直积分解的作用。

[复算范围](../../code/README.md) · [check08](../../original/code/check08.py) · [已记录的输出](../../original/code/results.txt)

## 对应条目

**T19**　弦图上顶点群为非平凡有限群。对诱导不交团的顶点子集最大化各团 $1-1/\prod_{v\in C}|F_v|$ 之和，得 $\gamma$。图积满足 $\log h_n=\gamma n\log n+O(n)$，图非完全时 $\log a_n=(\gamma-1)n\log n+O(n)$。

[E01](E01.md) · [原稿 E01](../../original/papers/E01.md) · [审查 §2](../../review/main.tex#L70)
