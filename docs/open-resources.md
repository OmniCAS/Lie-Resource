# 补充资源

唯一主书和完整 corpus 见[Canonical Main Book](main-book.md)。本页只记录主线之外的
补充来源，并把“可访问”“有源码”和“可再分发”分开。机器可读版本见
[`data/resources.yaml`](https://github.com/OmniCAS/Lie-Resource/blob/main/data/resources.yaml)。

## 首选材料

| 材料 | 难度与范围 | 可用格式 | 许可/再利用提示 |
| --- | --- | --- | --- |
| [Geck, *A Course on Lie Algebras and Chevalley Groups*](https://arxiv.org/abs/2404.11472) | **Canonical main book**；代数优先，推进到最高权和 Chevalley 群 | 完整 v3 TeX corpus、PDF | 使用 `build_main_book.py` 本地重建；本仓库不公开镜像全文 |
| [Etingof, *Lie Groups and Lie Algebras*](https://arxiv.org/abs/2201.09397) | 两学期研究生课程；补 PBW、李群和特征标 | PDF、实验 HTML、TeX source | arXiv non-exclusive distribution；源码只做本地处理，不视为可再发布 |
| [MIT OCW 18.755](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/) | 与 Etingof 课程配套的公开课程材料 | 课程页、完整讲义 PDF | 独立记录；OCW 材料采用 CC BY-NC-SA 4.0 |
| [Hall, *An Elementary Introduction to Groups and Representations*](https://arxiv.org/abs/math-ph/0005032) | 先讲矩阵李群；适合作为入口 | PDF、单文件 TeX source | 使用 arXiv `assumed-1991-2003` 分发许可；不视为下游可再发布 |
| [Milne, *Lie Algebras, Algebraic Groups, and Lie Groups*](https://www.jmilne.org/math/CourseNotes/) | 李代数与代数群关系 | 作者发布 PDF | 允许非商业个人纸质副本；不是开放源码许可 |

## 明确许可的源码型笔记

- [Imperial College MATH70062 Lie Algebras Notes](https://github.com/thefundamentaltheor3m/LieAlgebrasNotes)：
  Apache-2.0，按章组织 TeX 和编译 PDF；内容仍是 WIP。
- [Lie groups and Lie algebras course notes](https://github.com/gharib85/lie-grp)：
  CC BY-SA 4.0，包含约 14 讲的 TeX、习题和解答，偏李群及低秩表示。

## 配套习题资料

- [GauSyu/Humphreys](https://github.com/GauSyu/Humphreys)：按 GTM9 章节组织的习题解答 TeX。
  仓库未声明许可证，因此适合阅读和核对，不应直接复制进本仓库。

## 直接源码入口

```text
Geck v3 source: https://arxiv.org/src/2404.11472v3
Etingof source: https://arxiv.org/src/2201.09397
Hall source:    https://arxiv.org/src/math-ph/0005032
```

Canonical Geck source 应使用 `python scripts/build_main_book.py`；其他材料可用
[`scripts/fetch_arxiv_source.py`](https://github.com/OmniCAS/Lie-Resource/blob/main/scripts/fetch_arxiv_source.py)
下载到被 `.gitignore` 排除的 `downloads/` 目录。
