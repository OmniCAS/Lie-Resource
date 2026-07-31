# 开放资源

这里把“可访问”“有源码”和“可再分发”分开记录。机器可读版本见
[`data/resources.yaml`](https://github.com/OmniCAS/Lie-Resource/blob/main/data/resources.yaml)。

## 首选材料

| 材料 | 难度与范围 | 可用格式 | 许可/再利用提示 |
| --- | --- | --- | --- |
| [Etingof, *Lie Groups and Lie Algebras*](https://arxiv.org/abs/2201.09397) | 两学期研究生课程；范围最完整 | PDF、实验 HTML、TeX source | arXiv 源码可下载；MIT OCW 课程材料为 CC BY-NC-SA 4.0 |
| [Geck, *A Course on Lie Algebras and Chevalley Groups*](https://arxiv.org/abs/2404.11472) | 与 GTM9 高度对齐；Chevalley 理论强 | PDF、TeX source | arXiv 发布许可；再发布衍生物前需复核授权 |
| [Hall, *An Elementary Introduction to Groups and Representations*](https://arxiv.org/abs/math-ph/0005032) | 先讲矩阵李群；适合作为入口 | PDF、单文件 TeX source | 使用 arXiv `assumed-1991-2003` 分发许可；再发布前需复核授权 |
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
Etingof source: https://arxiv.org/src/2201.09397
Geck source:    https://arxiv.org/src/2404.11472
Hall source:    https://arxiv.org/src/math-ph/0005032
```

可用
[`scripts/fetch_arxiv_source.py`](https://github.com/OmniCAS/Lie-Resource/blob/main/scripts/fetch_arxiv_source.py)
下载到被 `.gitignore` 排除的 `downloads/` 目录。
