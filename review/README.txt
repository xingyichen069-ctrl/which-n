《维度、性质与操作》独立数学审查 ｜ 阅读与复算说明

阅读次序
  main.pdf     第 1 页为总评，第 2–11 页为分题审查，第 12 页列出具体改稿点和计算边界，
               第 13 页为文献。第 4 页的放宽版反例和第 5.1 节的下界是本次审查的推导，
               不是附件自身的定理。未主张发表优先权。
  审查索引.md  按 T、U 号查找全部 58 条的原文、报告页、复核范围和建议。
               各条的审查深度不同；有限检验通过不构成对任意输入的证明。

编译（不需要原附件或网络）
  将 main.tex、references.bib 放在同一目录。使用含 XeLaTeX、BibTeX、ctex、Fandol、
  amsmath、amssymb、booktabs、array、geometry、hyperref 的 TeX 发行版，依次运行：
    xelatex -halt-on-error main.tex
    bibtex main
    xelatex -halt-on-error main.tex
    xelatex -halt-on-error main.tex
  生成 main.pdf。不同版本或字体可能改变分页；可以按节号定位。已交付的 PDF 共 13 页。

独立复算（Python 3.10 或更新，仅标准库；不要用 -O 或 -OO，以免关闭断言）
    python3 check_finite.py
    python3 check_ratio.py
  两个程序均可在无输入文件、无网络的情况下复算数学部分，未导入附件程序。可选：
    python3 check_finite.py /path/to/Math_AI_Review.zip /path/to/FULL_TEXT.txt
  给出两个原始文件时，会多核对压缩包内部校验清单和 50 篇正文在文本文件中的逐字包含关系。
  这只验证两份材料的一致性和清单匹配，不能认证著作权、写作时间或出处。

  finite-results.txt 是带文件核对的实际输出；不提供附件时不会打印首行 Input。
  U09 以余数分半匹配覆盖全部子集；T12、T13 由生成树的路径公因数分型；T14 反演标号作用。
  T19 用全部五点弦图及指定直积的点稳定子，压缩重合的轨道表；未枚举所有图积的全部作用。
  T29 是奇偶重数模式，T35–36 是奇旋转阶的特征限制，都不直接检验仿射自由性。
  T37 枚举子空间并计算在置换 Sylow 群下的稳定子阶，核对报告新增的阶数引理及区间算术。
  其上界来自 F08 构造；最小值一般没有被确定。

  ratio-results.txt 的 H_G、H_C2、H_S3 均表示标号作用数除以 n!。前 40 项另用精确分数验证。
  大规模表的 R 为 H_G H_C2 / H_S3²；第二个数值列为 log(H_G / F05 显式主项)，使用自然对数。
  最后一列是截断尾和与相应已计算部分之比的常用对数上界估计；-inf 表示无截断。
  大规模计算为浮点数，末位可能因平台而变；该估计不含舍入误差，不是区间证明。
  本表不直接检验一般极限或传递概率。

输入文件的 SHA-256（原附件不随复核包二次分发）
  dd9c134f4fd0a4ee6b7c9a895768681f7495ea857fe1fdd5cd4a920143b98326  Math_AI_Review.zip
  da2440c64f35dc111e843ef36ef98fcbb5d9656cee0b446ab1628dade594eb8a  FULL_TEXT.txt
