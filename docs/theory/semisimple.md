# 半单李代数

以下默认 \(F\) 是特征零域；涉及根分解时通常再假设 \(F\) 代数闭。

## 根基、半单与约化

李代数 \(\mathfrak g\) 的可解根基 \(\operatorname{rad}\mathfrak g\) 是最大可解理想。

- \(\mathfrak g\) **半单**，若 \(\operatorname{rad}\mathfrak g=0\)。
- \(\mathfrak g\) **约化**，若伴随表示完全可约；在特征零下等价于
  \(\mathfrak g=Z(\mathfrak g)\oplus[\mathfrak g,\mathfrak g]\)，其中第二项半单。
- 半单李代数分解为有限个简单理想的直和。

Levi 分解进一步说明，一般有限维李代数可写为
\(\mathfrak g=\mathfrak s\ltimes\operatorname{rad}\mathfrak g\)，其中 \(\mathfrak s\) 半单。

## Killing 型与 Cartan 判据

Killing 型为

\[
\kappa(x,y)=\operatorname{tr}(\operatorname{ad}x\,\operatorname{ad}y).
\]

它是对称、不变双线性型：
\(\kappa([x,y],z)=\kappa(x,[y,z])\)。在特征零下：

- \(\mathfrak g\) 半单，当且仅当 \(\kappa\) 非退化；
- \(\mathfrak g\) 可解，当且仅当
  \(\kappa(x,y)=0\) 对所有 \(x\in[\mathfrak g,\mathfrak g]\)、\(y\in\mathfrak g\) 成立。

非退化性把理想的正交补再次变成理想，是简单理想直和分解的关键工具。

## Weyl 完全可约定理

若 \(\mathfrak g\) 半单且 \(V\) 是有限维 \(\mathfrak g\)-模，则每个子模都有不变补空间。
因此

\[
V\cong\bigoplus_i V_i
\]

可分解为不可约模直和。一个标准证明使用 Casimir 元素；另一个证明经由 Whitehead 引理。

## \(\mathfrak{sl}_2\) 模型

取基 \(e,f,h\)，满足

\[
[h,e]=2e,\qquad [h,f]=-2f,\qquad [e,f]=h.
\]

每个有限维不可约 \(\mathfrak{sl}_2\)-模由非负整数 \(n\) 唯一决定，维数为 \(n+1\)。
若 \(v_0\) 是最高权 \(n\) 的向量并令 \(v_i=f^iv_0\)，则

\[
hv_i=(n-2i)v_i,\quad fv_i=v_{i+1},\quad
ev_i=i(n-i+1)v_{i-1}.
\]

这里约定 \(v_{-1}=v_{n+1}=0\)。

权组成一条等差为 2 的字符串：\(n,n-2,\ldots,-n\)。半单李代数的每一个根都产生一个
这样的秩一子代数；根系的整数性和表示中的权串都由此而来。

## 从半单性到根

选择极大环面子代数 \(\mathfrak h\)。伴随表示相对 \(\mathfrak h\) 同时对角化：

\[
\mathfrak g=\mathfrak h\oplus\bigoplus_{\alpha\in\Phi}\mathfrak g_\alpha,
\qquad
\mathfrak g_\alpha=\{x:[h,x]=\alpha(h)x\}.
\]

这一步把李括号问题转成有限根集 \(\Phi\subset\mathfrak h^*\) 的欧氏组合问题。
