# 根系与权

## 根空间分解

对复半单李代数 \(\mathfrak g\) 和 Cartan 子代数 \(\mathfrak h\)，有

\[
\mathfrak g=\mathfrak h\oplus\bigoplus_{\alpha\in\Phi}\mathfrak g_\alpha.
\]

重要关系包括

\[
[\mathfrak g_\alpha,\mathfrak g_\beta]
\subseteq\mathfrak g_{\alpha+\beta},
\qquad
\kappa(\mathfrak g_\alpha,\mathfrak g_\beta)=0
\ \text{unless }\alpha+\beta=0.
\]

每个根空间是一维。可以选取 \(e_\alpha\in\mathfrak g_\alpha\)、
\(f_\alpha\in\mathfrak g_{-\alpha}\)，使它们与
\(h_\alpha=[e_\alpha,f_\alpha]\) 构成 \(\mathfrak{sl}_2\)-三元组。

## 余根与反射

根 \(\alpha\) 的余根记为 \(\alpha^\vee\)。整数配对
\(\langle\beta,\alpha^\vee\rangle\in\mathbb Z\) 定义反射

\[
s_\alpha(\lambda)=
\lambda-\langle\lambda,\alpha^\vee\rangle\alpha.
\]

由所有根反射生成的群 \(W\) 是 Weyl 群。它保持根系，并作用在根格、权格和表示的权上。

若 \(\alpha,\beta\in\Phi\)，沿 \(\alpha\) 方向穿过 \(\beta\) 的根形成连续的根串
\(\beta-p\alpha,\ldots,\beta+q\alpha\)，且
\(p-q=\langle\beta,\alpha^\vee\rangle\)。

## 正根与简单根

选择不穿过任何根的超平面方向，可以把根分为正根 \(\Phi^+\) 与负根。不能写成两个正根之和
的正根称为简单根。简单根集 \(\Delta=\{\alpha_1,\ldots,\alpha_r\}\) 是根空间的基，且每个根
在此基下的系数全同号。

Cartan 矩阵

\[
A=(a_{ij}),\qquad a_{ij}=\langle\alpha_j,\alpha_i^\vee\rangle
\]

满足 \(a_{ii}=2\)、\(a_{ij}\le0\)（\(i\ne j\)），并由 Dynkin 图编码。

## 分类

不可约约化有限根系分为

\[
A_n,\ B_n,\ C_n,\ D_n,\ E_6,\ E_7,\ E_8,\ F_4,\ G_2.
\]

其中 \(A_n\) 取 \(n\ge1\)，\(B_n,C_n\) 通常取 \(n\ge2\)，\(D_n\) 取 \(n\ge4\)；
低秩重合按通常约定处理。

经典型来自矩阵李代数；例外型由其 Dynkin 图和 Serre 关系统一构造。半单对象对应不可约
分量的直和，也就是 Dynkin 图的不连通并。

## 根格与权格

根格和权格分别为

\[
Q=\bigoplus_i\mathbb Z\alpha_i,
\qquad
P=\{\lambda:\langle\lambda,\alpha_i^\vee\rangle\in\mathbb Z\}.
\]

基本权 \(\omega_i\) 由
\(\langle\omega_i,\alpha_j^\vee\rangle=\delta_{ij}\) 定义。优势整权构成

\[
P^+=\bigoplus_i\mathbb Z_{\ge0}\omega_i.
\]

\(P/Q\) 同时反映单连通群的中心和不同群形式之间的差异。

## 计算清单

给定 Cartan 型，至少应能计算：简单根、正根、最高根、Cartan 矩阵、基本权、Weyl 群阶、
根格指数和低权 Weyl 轨道。
