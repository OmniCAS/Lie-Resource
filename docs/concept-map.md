# 概念图

李理论的主线可以压缩为四层：基本结构、半单结构、根数据和表示。

<pre class="mermaid">
graph TD
  A[Lie algebra] --> B[ideal and quotient]
  A --> C[representation]
  B --> D[solvable / nilpotent]
  D --> E[Engel and Lie theorems]
  A --> F[Killing form]
  F --> G[semisimple Lie algebra]
  G --> H[sl2 theory]
  G --> I[Cartan subalgebra]
  I --> J[root-space decomposition]
  H --> J
  J --> K[root system]
  K --> L[Weyl group]
  K --> M[Cartan matrix / Dynkin diagram]
  M --> N[Serre presentation]
  C --> O[weights]
  J --> O
  O --> P[highest-weight modules]
  P --> Q[Weyl character formula]
  N --> R[Chevalley basis]
  R --> S[integral form and Chevalley groups]
</pre>

## 关键依赖

- **Engel 定理**把“每个伴随算子幂零”提升为“整个李代数幂零”。
- **Lie 定理**把可解李代数的有限维表示化为上三角形式。
- **Killing 型非退化**在特征零下刻画半单性。
- 每个根生成一个 \(\mathfrak{sl}_2\) 子代数；因此根的整数性和反射性质来自
  \(\mathfrak{sl}_2\) 表示论。
- 抽象根系经过 Cartan 矩阵和 Dynkin 图得到分类；Serre 关系再从图重建李代数。
- 最高权理论把有限维不可约表示分类化为优势整权的组合问题。
- Chevalley 基把复半单李代数的结构常数整化，从而允许换到底环或有限域。

完整概念及前置关系位于
[`data/concepts.yaml`](https://github.com/OmniCAS/Lie-Resource/blob/main/data/concepts.yaml)。
