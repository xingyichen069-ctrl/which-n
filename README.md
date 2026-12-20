# which-n
An inquiry into the relationship between numbers, structures, and operations.


## For which natural numbers does a mathematical property hold, and what can the resulting set reveal about the underlying structure and its operations?

## 维度、性质与操作

这里收录 50 篇数学稿件及其独立审查，涉及开根与实现问题、虚自由群的子群增长、覆盖空间和辛结构。原稿与审查分开保存，可按题号对照证明、审查意见和复算结果。

[阅读审查报告（PDF，13 页）](review/main.pdf) · [查找 58 条主张](review/审查索引.md) · [阅读原稿全文](downloads/FULL_TEXT.txt) · [浏览分篇正文](original/papers)

## 从哪里开始

| 关注的问题 | 原文 | 对照审查报告 |
| --- | --- | --- |
| 普通子群和自由子群的增长系数何时相等？ | [T20 · E02](original/papers/E02.md) | 第 2 页：素阶子群与边作用的拼接 |
| 弦图上的图积怎样计数？ | [T19 · E01](original/papers/E01.md) | 第 2、12 页：交袋估计与有限检验范围 |
| 如何从增长上极限得到逐项渐近？ | [T21](original/papers/E03.md)、[T23](original/papers/E05.md)、[T24](original/papers/E06.md) | 第 3 页：连接件、计数误差与展开 |
| 精确渐近常数对假设有多敏感？ | [T34 · F05](original/papers/F05.md)、[格指数 · F06](original/papers/F06.md) | 第 4 页：比值复算及放宽假设后的反例 |
| 如何降低实现指定辛覆盖次数谱的维数？ | [T35–36 · F07](original/papers/F07.md)、[T37 · F08](original/papers/F08.md) | 第 5 页：更强的维数下界 |

> 这些材料是待检验的研究稿。审查深度因条目而异，有限算例不能替代一般证明。报告中的独立推导、反例和改稿建议没有改写进原稿；本仓库不代表正式同行评审或发表优先权认定。

## 原稿目录

[题目与结论清单](original/00_FIRST_PASS.txt) · [原始索引](original/index.json) · [原稿文献](original/REFERENCES.md) · [原稿说明](original/README.txt) · [原稿附带代码](original/code)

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

## 独立复核与编译

审查报告的 [LaTeX 源码](review/main.tex)、[BibTeX 文献库](review/references.bib)、[复核说明](review/README.txt) 和脚本均在 `review/`。该目录与 `original/code/` 中的原稿计算程序相互独立。

在仓库根目录使用 Python 3.10 或更新版本，仅需标准库，不要开启 `-O`：

```sh
python3 review/check_finite.py downloads/Math_AI_Review.zip downloads/FULL_TEXT.txt
python3 review/check_ratio.py
```

- [有限计算输出](review/finite-results.txt)：包括材料一致性、单位根零和、树枚举、子群计数、弦图、奇偶模式及维数下界检验。
- [渐近比值输出](review/ratio-results.txt)：小规模使用精确分数交叉验证；大规模使用浮点计算，截断估计不包括舍入误差。

在带有 XeLaTeX、BibTeX、ctex 与 Fandol 字体的 TeX 环境中编译报告：

```sh
cd review
xelatex -halt-on-error main.tex
bibtex main
xelatex -halt-on-error main.tex
xelatex -halt-on-error main.tex
```

## 下载和校验

| 文件 | 内容 |
| --- | --- |
| [Math_AI_Review.zip](downloads/Math_AI_Review.zip) | 原始压缩包，展开内容对应 `original/` |
| [FULL_TEXT.txt](downloads/FULL_TEXT.txt) | 同一批稿件的全文版 |
| [独立数学审查-源码与复核.zip](downloads/独立数学审查-源码与复核.zip) | 报告、索引、源码、文献、复算程序和输出，展开内容对应 `review/` |

[三个下载文件的 SHA-256](downloads/SHA256SUMS.txt) · [原包内部校验清单](original/SHA256SUMS.txt)
