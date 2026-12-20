# 三进与五进最小余体积算术格的共轭类下界

2026-12-20　独立核对稿。取 $`p=3,5`$，$`H_p=\mathrm{PSL}_2(\mathbb Q_p)`$，顶点稳定子 Haar 体积为 1。令 $`\eta_p`$ 为余体积 $`1/12`$ 的算术格按 $`H_p`$ 共轭所得的类数。以下证明

```math
\eta_3\ge3,\qquad \eta_5\ge2 .
```

每个域先分别造出两个在 $`\mathrm{PGL}_2(\mathbb Q_p)`$ 中也不共轭的算术格。三进域中进一步区分两个 $`\mathrm{PSL}_2(\mathbb Q_3)`$ 共轭类。本页只证下界。[下一页](conjugacy.md)另作穷举，给出精确值。

## 1. 两个相邻顶点上的四面体群

设 $`k`$ 是全实数域，$`v`$ 为满足 $`k_v=\mathbb Q_p`$ 的有限位，$`S=\lbrace v\rbrace`$，$`R=\mathcal O_{k,S}`$。在 Hamilton 四元数代数
```math
B=(-1,-1)_k,\qquad I^2=J^2=-1,\quad K=IJ=-JI
```
中取 $`h=(1+I+J+K)/2`$。每个实位上 $`B`$ 分歧，在 $`v`$ 上分裂。选取 $`B_v\simeq M_2(\mathbb Q_p)`$，使有理 Hurwitz 阶的 $`p`$ 进完成化对应 $`M_2(\mathbb Z_p)`$。记约化迹和约化范数为 $`\mathop{\mathrm{tr}}\nolimits`$ 和 $`\mathop{\mathrm{nr}}\nolimits`$，在此同构下就是矩阵的迹和行列式。用 $`[X]`$ 表示射影像。

群 $`A=\langle[I],[h]\rangle`$ 落在 $`H_p`$ 内，固定标准顶点 $`o=[\mathbb Z_p^2]`$。确实 $`I,h`$ 的范数都为 1，$`h^3=-1`$，且共轭作用循环置换 $`I,J,K`$，故 $`A\simeq V_4\rtimes C_3\simeq A_4`$。所用的局部同构及 Hurwitz 单位群见 [Chinburg 等，第 2 页](https://arxiv.org/pdf/1404.6091#page=2)。

对 $`T\in B^\times`$，若它在 $`v`$ 处属于 $`M_2(\mathbb Z_p)`$，且 $`\mathop{\mathrm{ord}}\nolimits_v\mathop{\mathrm{nr}}\nolimits(T)=1`$，则初等因子为 $`1,p`$，故 $`o'=[T]o`$ 与 $`o`$ 相邻。令
```math
\Gamma(T)=\langle A,[T]A[T]^{-1}\rangle\le H_p .
```
这里使用 $`H_p`$ 在 $`\mathrm{PGL}_2(\mathbb Q_p)`$ 中正规，$`[T]`$ 本身允许交换两色。

**树上的核对。** 顶点稳定子在 $`H_p`$ 中与 $`\mathrm{PSL}_2(\mathbb Z_p)`$ 经射影共轭相同。其有限子群模 $`p`$ 约化后单射。事实上，约化核中非单位元可取提升 $`1+p^jD`$，其中 $`j\ge1`$ 且 $`D`$ 模 $`p`$ 非零。由于 $`p`$ 为奇素数，取 $`p`$ 次幂使 $`j`$ 恰增一，取素于 $`p`$ 的正整数次幂保持 $`j`$ 不变，所得代表也不可能是 $`-1`$。

模 $`p`$ 后邻边对应 $`\mathbb P^1(\mathbb F_p)`$，在 $`\mathrm{PSL}_2(\mathbb F_p)`$ 中点稳定子阶是 $`p(p-1)/2`$。故 $`A`$ 的邻边稳定子阶整除 $`\gcd(12,p(p-1)/2)`$，在 $`p=3,5`$ 时分别为 3 和 2 的因子。每条邻边的轨道至少有 $`p+1`$ 条，故邻边传递。$`[T]A[T]^{-1}`$ 在 $`o'`$ 也如此。由树的连通性，$`\Gamma(T)`$ 在无向边上传递，在每种颜色的顶点上分别传递。

一旦 $`\Gamma(T)`$ 离散，上述两个顶点的稳定子恰为指定的两个 $`A_4`$。这是因为 $`p=3`$ 时剩余群阶为 12，$`p=5`$ 时剩余群阶为 60，但 $`\mathrm{PGL}_2(\mathbb Q_5)`$ 无 5 阶元。否则特征值比为原始五次单位根 $`\zeta`$，而 $`\zeta+\zeta^{-1}=\mathop{\mathrm{tr}}\nolimits(X)^2/\mathop{\mathrm{nr}}\nolimits(X)-2`$ 不在 $`\mathbb Q_5`$。两种情形下任何有限顶点群的阶均整除 12。于是 $`\Gamma(T)`$ 余紧，用一个颜色的顶点轨道按稳定子倒阶数计量，余体积为 $`1/12`$。同一计量说明这已是格的最小余体积。

## 2. 用三个生成元逐项验证算术性

下面两个 $`T`$ 各自与 $`h`$ 或 $`I`$ 交换。对应的 $`\Gamma(T)`$ 都可用三个范数一四元数 $`X_1,X_2,X_3`$ 的射影像生成，其中 $`X_1=I`$，$`X_2=h`$。只需验证
```math
\mathop{\mathrm{tr}}\nolimits(X_a)\in R\quad(1\le a\le3),\qquad
\mathop{\mathrm{tr}}\nolimits(X_aX_b)\in R\quad(1\le a\lt b\le3).
```
事实上，四元数的 Cayley–Hamilton 恒等式及其极化给出
```math
X_a^2=\mathop{\mathrm{tr}}\nolimits(X_a)X_a-1,\quad
XY+YX=\mathop{\mathrm{tr}}\nolimits(Y)X+\mathop{\mathrm{tr}}\nolimits(X)Y+
\big(\mathop{\mathrm{tr}}\nolimits(XY)-\mathop{\mathrm{tr}}\nolimits(X)\mathop{\mathrm{tr}}\nolimits(Y)\big)1 .
```
逐次交换逆序对并消除平方，按字长再按逆序数归纳，知 $`\mathcal O=R[X_1,X_2,X_3]`$ 由至多八个有序字 $`X_1^{e_1}X_2^{e_2}X_3^{e_3}`$ 作为 $`R`$ 模生成，其中 $`e_a\in\lbrace 0,1\rbrace`$。它含 $`I,h`$ 及二者的逆，因而含 $`J=hIh^{-1}`$ 及 $`K=IJ`$。所以 $`\mathcal O`$ 张成 $`B`$，是满秩 $`S`$ 阶。各 $`X_a^{-1}=\mathop{\mathrm{tr}}\nolimits(X_a)-X_a`$ 也在其中。

依 [Eisenmann 第 947 页 §7](https://ems.press/content/serial-article-files/32030#page=23)，$`\mathcal O^\times`$ 在 $`\mathrm{PGL}_2(\mathbb Q_p)`$ 中的射影像 $`L`$ 是算术格。故 $`\Gamma(T)\le L\cap H_p`$ 离散，§1 证明它是余紧格。又因 $`L`$ 离散而 $`\Gamma(T)\backslash\mathrm{PGL}_2(\mathbb Q_p)`$ 紧，$`[L:\Gamma(T)]`$ 有限。这里用到 $`H_p`$ 的指数是有限的平方类群的阶。由此得到与射影单位群的可公度性，故 $`\Gamma(T)`$ 是所需算术格。

## 3. 三进构造

取 $`k=\mathbb Q(\alpha)`$，$`\alpha=\sqrt{13}`$。素数 3 分裂，因为 $`X^2-13`$ 模 3 有两个单根。选 $`\alpha\equiv-1\bmod v`$ 的位 $`v`$，另一位为 $`v'`$。令
```math
a=4+\alpha,\qquad T=a+I+J+K,\qquad
\mathop{\mathrm{nr}}\nolimits(T)=a^2+3=8a .
```
有 $`N_{k/\mathbb Q}(a)=3`$ 且 $`a\equiv0\bmod v`$，故 $`T`$ 在 $`v`$ 处整、范数赋值恰为 1。

$`T`$ 与 $`h`$ 交换，故可取 $`X_1=I,X_2=h,X_3=I'=TIT^{-1}`$。单字迹依次为 $`0,1,0`$，且 $`\mathop{\mathrm{tr}}\nolimits(Ih)=\mathop{\mathrm{tr}}\nolimits(hI')=-1`$。把 $`I'`$ 按 $`I,J,K`$ 展开，$`I`$ 的系数为 $`(a^2-1)/(a^2+3)`$，于是
```math
\mathop{\mathrm{tr}}\nolimits(II')=-2\frac{a^2-1}{a^2+3}
=-2+\frac1a=-\frac{2+\alpha}{3}\in R .
```
在 $`v'`$ 处分子可被 3 整除，分母只可能在 $`v`$ 留下负赋值。由 §1–2 得到余体积 $`1/12`$ 的算术格。

## 4. 五进构造

取 $`k=\mathbb Q(\lambda)`$，其中 $`\lambda`$ 满足
```math
F(X)=X^3-X^2-3X+1=0 .
```
多项式无有理根，判别式为 $`148\gt 0`$，故 $`k`$ 是全实三次域。置
```math
T=1+\lambda I,\qquad b=\mathop{\mathrm{nr}}\nolimits(T)=1+\lambda^2 .
```
有 $`N_{k/\mathbb Q}(b)=F(i)F(-i)=(2-4i)(2+4i)=20`$。因此 $`(b)`$ 在 5 上仅有一个素因子 $`v`$，剩余次数和 $`b`$ 的赋值均为 1。因 $`5\nmid148`$，此位无分歧，$`k_v\simeq\mathbb Q_5`$。$`T`$ 在 $`v`$ 处整。

$`T`$ 与 $`I`$ 交换，可取 $`X_1=I,X_2=h,X_3=h'=ThT^{-1}`$。单字迹依次为 $`0,1,1`$，且 $`\mathop{\mathrm{tr}}\nolimits(Ih)=\mathop{\mathrm{tr}}\nolimits(Ih')=-1`$。共轭作用在 $`J,K`$ 平面上的矩阵为
```math
\frac1b\begin{pmatrix}1-\lambda^2&-2\lambda\\2\lambda&1-\lambda^2\end{pmatrix},
```
从而
```math
\mathop{\mathrm{tr}}\nolimits(hh')=-\frac{1-\lambda^2}{1+\lambda^2}
=1-\frac2b .
```
除 $`v`$ 外只需检查 2 上的位。$`F(X+1)=X^3+2X^2-2X-2`$ 在 2 处 Eisenstein，故 2 全分歧，只有一位 $`w`$，$`\mathop{\mathrm{ord}}\nolimits_w(2)=3`$。由范数 20 知 $`\mathop{\mathrm{ord}}\nolimits_w(b)=2`$，所以 $`2/b`$ 在 $`w`$ 处整。全部迹条件成立，§1–2 同样适用。

## 5. 区分两个共轭类

每个域的参照格取有理 Hurwitz 阶逆化 $`p`$ 后的射影单位群与 $`H_p`$ 的交。由 [Chinburg 等，定理 2.1 及第 4 页定理 2.3 之前](https://arxiv.org/pdf/1404.6091#page=3)，该射影单位群在顶点上传递，顶点稳定子为 $`A_4`$。约化范数是 $`p`$ 的整数次幂，故取交恰为保色子群，它在每色分别传递。这给出余体积 $`1/12`$ 的算术格 $`\Gamma_{\mathbb Q}`$。

对任一射影变换定义
```math
\tau([X])=\mathop{\mathrm{tr}}\nolimits(X)^2/\mathop{\mathrm{nr}}\nolimits(X).
```
此值与代表选择无关，在整个射影线性群共轭下不变。$`\Gamma_{\mathbb Q}`$ 的元素都有有理四元数代表，故此值全在 $`\mathbb Q`$。三进构造中 $`[II']`$ 的值为 $`(17+4\sqrt{13})/9\notin\mathbb Q`$。五进构造中 $`[hh']`$ 的值为 $`(1-2/b)^2`$，若它有理，则 $`1-2/b`$ 在三次域中次数至多 2，只能有理。这会使 $`\lambda^2=b-1`$ 有理，与 $`\lambda`$ 的次数为 3 矛盾。

故两次构造都与各自的有理参照格不共轭。两个最小格即使抽象同构，在算术格总数中仍需分别计入。

## 6. 三进情形还能再区分一类

沿用 §3 的 $`T`$，记 $`\Gamma_+=\Gamma(T)`$。把 $`T`$ 换成共轭四元数 $`\overline T=a-I-J-K`$，得到 $`\Gamma_-=\Gamma(\overline T)`$。其范数不变，仍与 $`h`$ 交换，§3 中 $`I`$ 的系数和三个生成元的迹条件也全相同。故 $`\Gamma_-`$ 也是余体积 $`1/12`$ 的算术格，§5 的非有理迹平方同样将它与 $`\Gamma_{\mathbb Q}`$ 区分。

因 $`[\overline T]=[T]^{-1}`$，两个邻点 $`[T]o`$ 与 $`[T]^{-1}o`$ 都被 $`[h]`$ 固定。约化后 $`[h]`$ 在四个邻点上是三循环，故它们是同一点 $`o'`$。又有
```math
N_{H_3}(A)=A .
```
事实上，$`A`$ 传递地作用在 $`o`$ 的邻边上，所以 $`o`$ 是它唯一的固定顶点，正规化子也固定 $`o`$。中心化 $`[I]`$ 和 $`[J]`$ 的射影元素在迹零四元数空间上只能将 $`I,J`$ 各自变为其正负号之一，因为共轭保持范数。于是它在基 $`I,J,K`$ 上的共轭作用只有四种可能，且这个作用在射影群上忠实。故 $`A`$ 的中心化子有限，正规化子模中心化子又嵌入 $`\mathop{\mathrm{Aut}}\nolimits(A)`$。由 §1 的顶点群阶数界，正规化子只能是 $`A`$。

若有 $`g\in H_3`$ 使 $`g\Gamma_+g^{-1}=\Gamma_-`$，左乘 $`\Gamma_-`$ 的适当元素可令 $`g`$ 固定 $`o`$。两格在 $`o`$ 的稳定子都是 $`A`$，故 $`g\in A`$，从而两格相等。比较在 $`o'`$ 的稳定子，得到
```math
[T]A[T]^{-1}=[T]^{-1}A[T].
```
故 $`[T]^2`$ 正规化 $`A`$，而且它的行列式为平方，属于 $`H_3`$，所以应在 $`A`$ 中。但由 §5 定义的不变量，
```math
\tau([T]^2)=\big(\tau([T])-2\big)^2
=\big(a/2-2\big)^2=13/4 .
```
$`A`$ 中的元素阶只可能是 $`1,2,3`$，相应的 $`\tau`$ 值依次为 $`4,0,1`$，矛盾。至此得到三个不同的 $`H_3`$ 共轭类。
