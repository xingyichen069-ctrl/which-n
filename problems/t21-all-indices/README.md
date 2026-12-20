# 怎样从上极限走到每个充分大指数的展开？

[首页](../../README.md) · [其他问题](../README.md) · [文献](../../REFERENCES.md) · [原稿与审查对照](../../INDEX.md)

**高优先 · 递进结果**　T21 给出所有大指数的主项，T23 在非虚循环情形比较全部作用与传递作用，T24 再用半代数选择和 Puiseux 展开把对数误差压至对数级。

## 证明与配读

- [E03　从上极限到每个充分大的指数](E03.md)
- [E05　从全部作用到传递作用只损失多项式](E05.md)
- [E06　对数增长的有理幂展开](E06.md)

配读与对照　[E02](../t20-euler-equality/E02.md) · [E08](../../notes/E08.md)

## 复核问题

按 E02 §1、E03 §4–5、E05 §2–4、E06 §1–3 复核。分别检查补点重数、非虚循环假设、不同驻点分支的最终比较。给出对数展开不等于得到计数的乘法常数。

[复算范围](../../code/README.md) · [check08](../../original/code/check08.py) · [已记录的输出](../../original/code/results.txt)

## 对应条目

**T21**　对每个无限有限生成虚自由群，所有充分大 $n$ 均有 $`a_n\gt 0`$ 且 $\log a_n=\mu n\log n+O_G(n)$。不限制 $n$ 在某个等差数列。

[E03](E03.md) · [原稿 E03](../../original/papers/E03.md) · [审查 §3](../../review/main.tex#L83-L85)

**T23**　非虚循环、有限生成虚自由群满足 $\log a_n=\log H_n+O_G(\log n)$，且局部作用类型多面体上的极值给出同一精度的公式。随机作用以趋一概率有大小 $`\gt n-J_G`$ 的轨道。附虚循环边界。

[E05](E05.md) · [原稿 E05](../../original/papers/E05.md) · [审查 §3](../../review/main.tex#L87-L89)

**T24**　无限有限生成虚自由群有 $\log a_n=\mu\log(n!)+n\log A+\sum_r b_r n^r+O_G(\log n)$，有限个 $`0\lt r\lt 1`$ 为有理数，$`A\gt 0,b_r`$ 为实代数数。论证涉及半代数选择、驻点方程与 Puiseux 展开。

[E06](E06.md) · [原稿 E06](../../original/papers/E06.md) · [审查 §3](../../review/main.tex#L91-L92)
