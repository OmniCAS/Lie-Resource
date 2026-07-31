# 基础结构

## 定义

设 \(F\) 为域。李代数是一个 \(F\)-向量空间 \(\mathfrak g\)，带有双线性映射
\([\ ,\ ]:\mathfrak g\times\mathfrak g\to\mathfrak g\)，满足

\[
[x,x]=0,\qquad [x,[y,z]]+[y,[z,x]]+[z,[x,y]]=0.
\]

第二个恒等式是 Jacobi 恒等式。若 \(\operatorname{char}F\ne2\)，第一式等价于
\([x,y]=-[y,x]\)。

## 基本例子

- 任意结合代数以交换子 \([x,y]=xy-yx\) 成为李代数；特别地有
  \(\mathfrak{gl}(V)=\operatorname{End}(V)\)。
- \(\mathfrak{sl}_n(F)=\{x:\operatorname{tr}x=0\}\)。
- 保持非退化对称型或交替型的无穷小变换分别给出 \(\mathfrak{so}_n\) 和
  \(\mathfrak{sp}_{2n}\)。
- 一个代数 \(A\) 的导子构成李代数 \(\operatorname{Der}(A)\)。
- 每个 \(x\in\mathfrak g\) 给出内导子
  \(\operatorname{ad}x:y\mapsto[x,y]\)，且
  \([\operatorname{ad}x,\operatorname{ad}y]=\operatorname{ad}[x,y]\)。

## 子代数、理想和商

子空间 \(\mathfrak h\subseteq\mathfrak g\) 若对括号封闭，就是子代数。若进一步
\([\mathfrak g,\mathfrak a]\subseteq\mathfrak a\)，则 \(\mathfrak a\) 是理想，此时商空间
\(\mathfrak g/\mathfrak a\) 继承李括号。

同态 \(\varphi:\mathfrak g\to\mathfrak l\) 满足
\(\varphi([x,y])=[\varphi(x),\varphi(y)]\)。核是理想，像是子代数，并有第一同构定理
\(\mathfrak g/\ker\varphi\cong\operatorname{im}\varphi\)。

## 表示

\(\mathfrak g\) 在 \(V\) 上的表示是李代数同态
\(\rho:\mathfrak g\to\mathfrak{gl}(V)\)。等价地，\(V\) 是一个 \(\mathfrak g\)-模，满足

\[
[x,y]v=x(yv)-y(xv).
\]

伴随表示是最重要的内在表示。它的核是中心
\(Z(\mathfrak g)=\{x:[x,\mathfrak g]=0\}\)。

## 可解与幂零

导出列和下中心列分别定义为

\[
\mathfrak g^{(0)}=\mathfrak g,\quad
\mathfrak g^{(i+1)}=[\mathfrak g^{(i)},\mathfrak g^{(i)}],
\]

\[
\gamma_1\mathfrak g=\mathfrak g,\quad
\gamma_{i+1}\mathfrak g=[\mathfrak g,\gamma_i\mathfrak g].
\]

导出列终止于零称为可解；下中心列终止于零称为幂零。幂零蕴含可解，反之不成立。
上三角矩阵李代数可解，严格上三角矩阵李代数幂零。

## 两个三角化定理

**Engel 定理。** 若 \(\mathfrak g\) 有限维且每个 \(\operatorname{ad}x\) 都是幂零算子，
则 \(\mathfrak g\) 是幂零李代数。

**Lie 定理。** 设 \(F\) 代数闭且特征为零。若 \(\mathfrak g\) 可解，\(V\ne0\) 是有限维
\(\mathfrak g\)-模，则 \(V\) 中存在公共权向量。迭代后，\(\rho(\mathfrak g)\) 可同时上三角化。

二者的方向不同：Engel 从每个算子的幂零性推导代数结构，Lie 定理从代数可解性推导表示的
三角形式。

## 低维检查清单

对一个由结构常数给出的李代数，依次计算：

1. Jacobi 恒等式；
2. 中心、导出代数和下中心列；
3. 伴随矩阵与 Killing 型；
4. 最大可解理想；
5. 是否存在明显的三角矩阵实现。
