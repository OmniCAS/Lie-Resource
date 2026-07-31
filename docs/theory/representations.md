# 表示理论

设 \(\mathfrak g\) 为复半单李代数，\(\mathfrak h\) 为 Cartan 子代数。

## 权分解

有限维 \(\mathfrak g\)-模 \(V\) 相对 \(\mathfrak h\) 分解为

\[
V=\bigoplus_{\lambda\in\mathfrak h^*}V_\lambda,
\qquad
V_\lambda=\{v:hv=\lambda(h)v\ \text{for all }h\in\mathfrak h\}.
\]

若 \(x_\alpha\in\mathfrak g_\alpha\)，则
\(x_\alpha V_\lambda\subseteq V_{\lambda+\alpha}\)。根向量因此充当权格上的提升和降低算子。

## 最高权

选择正根后，若非零向量 \(v\) 满足

\[
\mathfrak n^+v=0,
\qquad
hv=\lambda(h)v,
\]

则称其为最高权向量，\(\lambda\) 为最高权。不可约有限维模由最高权唯一决定。

**最高权分类。** 映射

\[
\lambda\in P^+\longmapsto L(\lambda)
\]

给出优势整权与有限维不可约 \(\mathfrak g\)-模同构类之间的双射。
有限维条件本质上来自每个简单根对应的 \(\mathfrak{sl}_2\) 子代数。

## 标准模与不可约商

由 \(U(\mathfrak g)\) 对最高权关系取商，可以构造最高权模。Verma 模 \(M(\lambda)\)
具有唯一最大真子模，其不可约商为 \(L(\lambda)\)。GTM 009 使用“标准循环模”的语言处理
相同结构，并重点讨论 \(\lambda\in P^+\) 时的有限维商。

## 形式特征标

若 \(m_V(\mu)=\dim V_\mu\)，定义

\[
\operatorname{ch}V=\sum_\mu m_V(\mu)e^\mu.
\]

它把直和变为加法、张量积变为乘法，并在 Weyl 群下不变。设
\(\rho=\tfrac12\sum_{\alpha\in\Phi^+}\alpha\)，Weyl 特征标公式为

\[
\operatorname{ch}L(\lambda)=
\frac{\sum_{w\in W}\det(w)e^{w(\lambda+\rho)}}
     {\sum_{w\in W}\det(w)e^{w\rho}}.
\]

分母也可写为
\(e^\rho\prod_{\alpha\in\Phi^+}(1-e^{-\alpha})\)。

## 重数

- **Freudenthal 递推**从较高权重数递推较低权重数；
- **Kostant 重数公式**用正根分拆函数和 Weyl 群交错和计算 \(m_{L(\lambda)}(\mu)\)；
- **Weyl 维数公式**由特征标在单位元处的极限给出

\[
\dim L(\lambda)=
\prod_{\alpha\in\Phi^+}
\frac{\langle\lambda+\rho,\alpha^\vee\rangle}
     {\langle\rho,\alpha^\vee\rangle}.
\]

## 低秩训练

1. 写出 \(\mathfrak{sl}_2\) 的全部不可约模及 Clebsch--Gordan 分解；
2. 画出 \(\mathfrak{sl}_3\) 基本表示及伴随表示的权图；
3. 用 Weyl 维数公式核验 \(A_2\)、\(B_2\)、\(G_2\) 的几个基本权；
4. 比较根格 \(Q\) 与权格 \(P\) 对哪些最高权可下降到不同群形式的影响。
