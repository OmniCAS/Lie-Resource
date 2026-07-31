# 学习路线

下面是一条 12 周、每周约 6--8 小时的路线。GTM 009 提供经典主线，Etingof 和 Geck
用于补充解释、例子和现代组织方式。

| 周 | 主题 | 应掌握的结果 | 建议材料 |
| ---: | --- | --- | --- |
| 1 | 定义与例子 | 子代数、理想、商、同态、伴随表示 | GTM9 §§1--2；Hall Ch. 3 |
| 2 | 可解与幂零 | 导出列、下中心列、Engel 定理 | GTM9 §3；Etingof §§16--18 |
| 3 | Lie 定理与 Jordan--Chevalley | 同时上三角化、半单/幂零部分 | GTM9 §4；Geck Ch. 1 |
| 4 | 半单性 | Killing 型、Cartan 判据、根基、Weyl 完全可约 | GTM9 §§5--6 |
| 5 | \(\mathfrak{sl}_2\) | 有限维不可约模、权串、提升/降低算子 | GTM9 §7 |
| 6 | 根空间分解 | Cartan 子代数、根、\(\mathfrak{sl}_2\)-三元组 | GTM9 §8 |
| 7 | 抽象根系 | 简单根、正根、Weyl 群、Cartan 矩阵 | GTM9 §§9--10 |
| 8 | 分类 | Dynkin 图、经典型与例外型、根格和权格 | GTM9 §§11--13 |
| 9 | Cartan/Borel 与存在性 | 共轭、\(U(\mathfrak g)\)、PBW、Serre 关系 | GTM9 Chs. IV--V |
| 10 | 最高权表示 | 标准循环模、有限维判据、不可约模分类 | GTM9 §§20--21 |
| 11 | 特征标与重数 | Freudenthal、Kostant、Weyl 特征标公式 | GTM9 §§22--24 |
| 12 | Chevalley 理论与计算 | Chevalley 基、整数形式、模素数约化 | GTM9 Ch. VII；Geck Chs. 3--4 |

## 每周固定动作

1. 写一页定义和定理依赖图；
2. 完成至少两个低秩例子；
3. 选择三道练习，分别覆盖证明、计算和反例；
4. 将新符号加入[中英术语表](glossary.md)；
5. 用 SageMath 或手算核验一个根系/Weyl 群/特征标计算。

## 三条不同入口

### 代数入口

直接从 GTM 009 开始。适合已熟悉模论和双线性型、希望尽快到达半单分类与最高权理论的读者。

### 几何入口

先读 Hall 的矩阵李群、指数映射和 BCH，再进入 GTM 009。适合希望理解李代数为何是李群的
“无穷小化”的读者。

### 计算入口

把本仓库和 [OmniCAS/SageTutorial](https://github.com/OmniCAS/SageTutorial) 并行使用：
每学到一个根系、Weyl 群或表示，就在 SageMath 中构造并核验。
