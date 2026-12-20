# 有限算例与复算范围

[首页](../README.md) · [输出记录](../original/code/results.txt)

使用 Python 3.10 或更高版本的标准库。请在仓库根目录运行以下命令，保留断言。

```sh
python -X utf8 original/code/run.py --full
```

省略 --full 时采用较小规模。浮点尾数和迭代顺序可能随环境变化。枚举只核对列出的模型，不证明无限族或渐近余项。

| 程序 | 检查范围 | 相关材料 |
|---|---|---|
| [check01](../original/code/check01.py) | 二元域二阶含幺子代数和非线性例子 | [A02](../problems/u01-operations/A02.md) |
| [check02](../original/code/check02.py) | 四题有限算例、时刻集和轨道下界。单位根枚举用 15 次，原题用 35 次 | [B02](../problems/u08-four-problems/B02.md) · [B03](../problems/u08-four-problems/B03.md) · [B09](../problems/u12-orbits/B09.md) · [B10](../problems/u12-orbits/B10.md) |
| [check03](../original/code/check03.py) | 四个位置的二元图及放宽容量后的构造 | [B11](../problems/u12-orbits/B11.md) |
| [check04](../original/code/check04.py) | 权重、成功表、门槛及矩阵重数的有限算例 | [C01](../problems/t01-root-implications/C01.md) · [C03](../problems/t03-rule-cost/C03.md) · [C04](../problems/t03-rule-cost/C04.md) · [C05](../problems/t01-root-implications/C05.md) · [C11](../problems/t03-rule-cost/C11.md) |
| [check05](../original/code/check05.py) | 树费用与单根类成本。调用 check04.py 中的函数 | [C10](../problems/t10-optimal-types/C10.md) |
| [check06](../original/code/check06.py) | 最优同构类型与极值小例 | [D01](../problems/t10-optimal-types/D01.md) · [D02](../problems/t10-optimal-types/D02.md) |
| [check07](../original/code/check07.py) | 群树置换计数与子群数 | [D03](../problems/t14-counting-fibres/D03.md) · [D04](../problems/t14-counting-fibres/D04.md) |
| [check08](../original/code/check08.py) | 弦图、嵌入、树及自由积，--six 加入六点枚举 | [E01](../problems/t19-chordal-graphs/E01.md) · [E02](../problems/t20-euler-equality/E02.md) · [E04](../problems/t22-growth-spectrum/E04.md) · [E06](../problems/t21-all-indices/E06.md) · [E07](../problems/t25-local-formulas/E07.md) |
| [check09](../original/code/check09.py) | 覆盖、测量与群作用，--large 运行扩展规模。含浮点近似 | [F01](../problems/t27-flat-covers/F01.md) · [F02](../problems/t27-flat-covers/F02.md) · [F03](../problems/t32-test-width/F03.md) · [F04](../problems/t33-parallel-structures/F04.md) · [F05](../problems/t34-exact-asymptotics/F05.md) · [F07](../problems/t35-odd-covers/F07.md) |

T20 和 T19 的有限核对在 check08.py 的 amalgams() 与 chordal()。前者比较两种二阶嵌入，后者只枚举二阶顶点群。T34 的数值范围见 [F09](../notes/F09.md)。

## 独立审查的两项复算

[复核说明](../review/README.txt)记录了输入、算法和误差。这里的程序独立于上面九组原稿程序。以下命令在仓库根目录运行。

~~~sh
python -X utf8 review/check_finite.py downloads/Math_AI_Review.zip downloads/FULL_TEXT.txt
python -X utf8 review/check_ratio.py
~~~

- [有限检查](../review/check_finite.py)与[输出](../review/finite-results.txt)覆盖了 35 次单位根的全部子集、指定的树与群作用及 T37 加强下界用到的两个有限模型。T19 的五点测试只涉及经全直积分解的作用。
- [比值检查](../review/check_ratio.py)与[输出](../review/ratio-results.txt)给出了 T34 换位合并例直至四百万的样本。前 40 项用精确分数交叉核对。大规模浮点结果的末位可能随环境变化，截断误差估计不包含舍入误差。
