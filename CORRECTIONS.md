# 勘误与证明补充

[返回首页](README.md) · [条目索引](INDEX.md)

[独立审查 §12.1](review/main.tex#L259-L266)提出四处修订。下表左侧链接保留送审文本，右侧链接指向分题稿。审查报告按原稿计行，原始压缩包及其校验值保持不变。

| 审查对象 | 修订位置 | 改动 |
|---|---|---|
| [原稿 B03](original/papers/B03.md) · [审查意见](review/main.tex#L260) | [U10](problems/u08-four-problems/B03.md) | 补上对初位的存在量词 |
| [原稿 C02](original/papers/C02.md) · [审查意见](review/main.tex#L262) | [T02](problems/t02-loop-roots/C02.md) | 区分同调表的实现条件和排除八倍的附加条件 |
| [原摘要 U06](original/00_FIRST_PASS.txt) · [原稿 A03](original/papers/A03.md) · [审查意见](review/main.tex#L264) | [U06 摘要](INDEX.md#u06) · [A03](problems/u01-operations/A03.md) | 补回离散值域的假设 |
| [原稿 A01](original/papers/A01.md) · [审查意见](review/main.tex#L266) | [U02](problems/u01-operations/A01.md) | 明确首次在 16 分开的两种指标 |

## B03 / U10 · 先选初位，再检查所有时刻

[轨道命题](problems/u08-four-problems/B03.md) 的量词是对每对固定的 $n,T$，存在同一组初位对所有时刻有效。取 $`n=3,T=\{0,1\}`$，$`x_j=j`$ 可行，$`x_j=-j`$ 在时刻 1 全部相撞。素数判据无法保证每个预先给定的排列都好。[差分补证](problems/u08-four-problems/B07.md) 补明 $p\mid n$，[跨长度问题](problems/u12-orbits/B09.md) 另行说明整数表的量词。

## C02 / T02 · 替换同调次数时的例外

[闭路三表](problems/t02-loop-roots/C02.md) 中，保持逐点表和同伦表不变，同调表可为任意 $6\mid s$ 的正约数集。还要排除 8 就必须有 $8\nmid s$。最小例外是 $s=24$。圆群闭子群的论证另补有限步形成任意细网的理由。

## A03 / U06 · 精确的有限记录与闭包

[有限观察](problems/u01-operations/A03.md) 的原证明采用离散值域。条目摘要已补回这个条件。非离散值域下，两套行为可以闭包相同而记录不同。文中另给一般值域下通过有限投影的闭包重建乘积闭包的公式。

## A01 / U02 · 两种不同的指标

[元数与层数](problems/u01-operations/A01.md) 比较连续幂等循环运算的元数与基本群为 $C_8$ 的空间的连通覆盖层数。二者从 1 到 15 的判断相同，16 处才分开。若比较素数集 $`\{2\}`$、$`\{2,5\}`$ 对应的两张元数表，5 处已经不同。

## U18 · 独立成文

[整数割证明](problems/t33-parallel-structures/cuts.md) 把 F04 第 3、4、6 节中的矩阵测量和唯一性论证改写成直接的零一矩阵构造。沿用原条目，不重复计入成果数。

## 审查报告的独立推导

以下两项来自[独立审查报告](review/main.pdf)。原稿、审查和分题稿分开引用，编号与归属沿用送审版本。

- **T34**　[审查 §4](review/main.tex#L95-L121)给出放宽中心化子条件后的反例，并将换位合并例复算到四百万。[分题页](problems/t34-exact-asymptotics/README.md)列出比值的变化和反例的计算。
- **T37**　[审查 §5.1](review/main.tex#L131-L147)利用自由仿射作用的必要条件加强了任意完整群情形的维数下界。[分题页](problems/t35-odd-covers/README.md)并列两组区间。T35 的实现构造和 T36 的二面体情形不受此次加强影响。

**文献补充。** [审查 §8](review/main.tex#L196)指出 T17 中区分有限商的存在性可由 Bridson–Piwek 定理 B 推出。[D05](problems/t14-counting-fibres/D05.md)补上该定理的适用理由，单列仍须核实的定量结论。
