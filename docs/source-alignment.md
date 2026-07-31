# 主书与对照教材

## 规则

Geck v3 是唯一决定任务顺序和定位的书。下面的 GTM 9、Carter、Etingof 映射用于补证明、
习题和扩展，不把主线改成多套目录。

| Geck canonical mainline | GTM 009 | Roger Carter | Etingof |
| --- | --- | --- | --- |
| Ch. 1：基础、表示、Lie 定理、经典型 | Chs. I--II 前半 | Chs. 1--3、8 | Lie algebras；representations；solvable/nilpotent |
| Ch. 2：权、Weyl 群、半单性、结构常数 | Ch. II 后半、Ch. III | Chs. 4--8 | semisimple/reductive；root systems；Weyl group |
| Ch. 3：GCM、有限根系、Kac--Moody 入口、Chevalley 群 | Chs. III、V、VII | Chs. 6--9、14--18 | Dynkin diagrams；construction；PBW/Serre |
| Ch. 4：权格、最高权模、admissible lattice、Chevalley 群 | Chs. VI--VII | Chs. 10、12--13、19--20 | highest-weight representations；Weyl character formula |

## Carter 的有限型—仿射型路线

Roger W. Carter 的 *Lie Algebras of Finite and Affine Type*（Cambridge Studies in
Advanced Mathematics 96）内容顺序为：

- Chs. 1--8：有限维李代数、Cartan 分解、根系、Weyl 群、Dynkin 图和简单李代数；
- Chs. 9--13：包络代数、Verma 模、特征标、维数公式和基本表示；
- Chs. 14--16：广义 Cartan 矩阵、Kac--Moody 代数、仿射 GCM、Weyl 群和根系；
- Chs. 17--18：仿射 Kac--Moody、loop algebra、中心扩张和扭曲实现；
- Chs. 19--20：可对称化及仿射 Kac--Moody 代数的表示；
- Ch. 21：Borcherds 李代数。

官方目录：<https://assets.cambridge.org/97805218/51381/toc/9780521851381_toc.pdf>。
完整正文仍是 Cambridge 版权内容；若用户提供合法副本，可按主书相同 schema 接入本地 corpus。

## GTM 009 的角色

GTM 009 仍是紧凑、经典的有限维半单李代数和表示论参考，并保留七章、§1--§27 的
机器目录。但它没有公开的出版社 TeX，因此当前不承担可重建全文的 canonical 角色。

## Etingof 的角色

Etingof 的完整 TeX 用于补足 Geck 主线中较简略或不以同样方式组织的内容，特别是：

- universal enveloping algebra 与 PBW；
- BCH、李群与李代数的关系；
- 完全可约、最高权与 Weyl 特征标的替代证明；
- 紧李群、实形式和更广的几何背景。

所有补充笔记最终仍挂接到一个 `geck-v3...` 单元，保证下游数据只有一条总线。
