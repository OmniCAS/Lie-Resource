# Chevalley 理论

Chevalley 理论把复半单李代数的结构常数整化，使同一套根数据可以在不同域和环上实现。

## Chevalley 基

对简单根选取 \(e_i,f_i,h_i\)，并为每个根选择根向量 \(e_\alpha\)。适当归一化后可得到基

\[
\{h_1,\ldots,h_r\}\cup\{e_\alpha:\alpha\in\Phi\},
\]

其括号关系包括

\[
[h_i,e_\alpha]
=\langle\alpha,\alpha_i^\vee\rangle e_\alpha,
\qquad
[e_\alpha,e_{-\alpha}]=h_\alpha,
\]

以及在 \(\alpha+\beta\in\Phi\) 时

\[
[e_\alpha,e_\beta]=N_{\alpha,\beta}e_{\alpha+\beta},
\qquad N_{\alpha,\beta}\in\mathbb Z.
\]

整数性的关键来自根串和对应的 \(\mathfrak{sl}_2\) 表示。

## 整数形式与换底

Chevalley 基的整数张成
\(\mathfrak g_\mathbb Z\) 对括号封闭。对任意交换环 \(R\)，可以换底得到

\[
\mathfrak g_R=R\otimes_\mathbb Z\mathfrak g_\mathbb Z.
\]

当 \(R=\mathbb C\) 时恢复原复李代数；当 \(R\) 是有限域时得到有限特征下的李代数。
坏素数处可能出现额外中心、非简单性或结构退化，因此“换底后仍简单”需要逐型判断。

## 从幂零根算子到群

在 admissible 整格表示 \(V_\mathbb Z\) 上，根向量的 divided powers
\(\rho(e_\alpha)^m/m!\) 保持该整格。因而下面的指数实际是具有整数矩阵系数的有限多项式：

\[
x_\alpha(t)=\exp(t\rho(e_\alpha)).
\]

由所有根子群 \(x_\alpha(t)\) 生成的群给出 Chevalley 群。交换关系由根系和整数结构常数
控制；先在整数上构造再换底后，该定义可用于任意域，而不要求域中每个 \(m!\) 可逆。

## 需要区分的对象

- 抽象根系或根数据；
- 由 Serre 关系定义的李代数；
- 李代数的整数形式；
- 选定最高权表示中的整格；
- 单连通型、伴随型及中间等原群形式；
- 有限域上取点得到的有限群。

它们共享 Dynkin 型，但不应混为同一个对象。

## 与 GTM 009 和 Geck 的分工

GTM 009 Chapter VII 给出 Chevalley 基、Kostant 定理和 admissible lattice 的经典紧凑路线。
Geck 的开放讲义进一步强调 canonical basis、非伴随型群和算法实现，适合做本章的主要补充材料。
