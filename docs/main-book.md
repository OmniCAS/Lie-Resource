# Canonical Main Book

## 唯一主线

Lie Resource 当前唯一的 canonical textbook 是 Meinolf Geck 的
*A Course on Lie Algebras and Chevalley Groups*，固定到 arXiv `2404.11472v3`。
后续没有特别说明的学习、抽取、概念对齐和计算任务，都按这里的 `unit_id` 顺序推进。
GTM 009、Roger Carter 和 Etingof 是补充或对照，不另起一条互相竞争的主线。

## 已经实际生成的资源

| 项目 | 值 |
| --- | ---: |
| 原始入口 | `kliech25.tex` |
| 原始 TeX 大小 | 949,527 bytes |
| 字符数 | 949,525 |
| 逻辑行数 | 18,531 |
| 主章 | 4 |
| 正式小节 | 29 |
| 可寻址单元 | 43 |
| 原始/重建 SHA-256 | `3090887c4c6ea3f707b2ee44830ab37fffe748847226ecf0649958d3aaf8d855` |
| 完整覆盖 | `true` |

这不是目录推测：生成器把完整 TeX 切成 43 段，再按 manifest 顺序逐字节拼接；重建哈希与
上游 `kliech25.tex` 完全相同。

## 一条命令重建

```bash
python -m pip install -e ".[docs]"
python scripts/build_main_book.py
python scripts/main_book.py verify
```

生成目录默认被 Git 忽略，但是真实存在于本地：

```text
downloads/main-book/geck-v3/
├── upstream/kliech25.tex       # 完整、未改写的上游 TeX
├── upstream/stml-l.cls
├── units/tex/                  # 43 个精确 TeX 分片
├── units/text/                 # 去注释的搜索投影
├── manifest.json               # ID、标题、行号、字节范围、哈希
└── README.md
```

公开仓库保存生成器和 [`data/main-book-manifest.json`](https://github.com/OmniCAS/Lie-Resource/blob/main/data/main-book-manifest.json)，
因此全新 clone 可以重建同一份 corpus，同时不会把许可状态不允许镜像的第三方全文重新发布。

## 直接使用

```bash
# 查看整本书的稳定单元
python scripts/main_book.py list

# 查看第四章
python scripts/main_book.py list --chapter 4

# 读取最高权模一节的精确 TeX
python scripts/main_book.py show geck-v3.chapter.4.section.3

# 获得文件路径，供其他 agent、RAG 或解析程序读取
python scripts/main_book.py path geck-v3.chapter.4.section.3

# 全书搜索
python scripts/main_book.py search "highest weight" --limit 20
```

## 主线章节

### Chapter 1: Introducing Lie algebras

- `geck-v3.chapter.1.section.1`（源文件 L597--L925）：Non-associative algebras
- `geck-v3.chapter.1.section.2`（源文件 L926--L1351）：Matrix Lie algebras and derivations
- `geck-v3.chapter.1.section.3`（源文件 L1352--L1702）：Solvable and semisimple Lie algebras
- `geck-v3.chapter.1.section.4`（源文件 L1703--L2131）：Representations of Lie algebras
- `geck-v3.chapter.1.section.5`（源文件 L2132--L2561）：Lie's Theorem
- `geck-v3.chapter.1.section.6`（源文件 L2562--L2862）：The classical Lie algebras
### Chapter 2: Semisimple Lie algebras

- `geck-v3.chapter.2.section.1`（源文件 L2961--L3402）：Weights and weight spaces
- `geck-v3.chapter.2.section.2`（源文件 L3403--L3936）：Lie algebras of Cartan-Killing type
- `geck-v3.chapter.2.section.3`（源文件 L3937--L4435）：The Weyl group
- `geck-v3.chapter.2.section.4`（源文件 L4436--L5052）：Semisimplicity
- `geck-v3.chapter.2.section.5`（源文件 L5053--L5518）：Classical Lie algebras revisited
- `geck-v3.chapter.2.section.6`（源文件 L5519--L6106）：The structure constants $N_alpha,beta$
- `geck-v3.chapter.2.section.7`（源文件 L6107--L6854）：Lusztig's canonical basis
### Chapter 3: Generalised Cartan matrices

- `geck-v3.chapter.3.section.1`（源文件 L6974--L7909）：Classification
- `geck-v3.chapter.3.section.2`（源文件 L7910--L8682）：Finite root systems
- `geck-v3.chapter.3.section.3`（源文件 L8683--L9210）：A glimpse of Kac-Moody theory
- `geck-v3.chapter.3.section.4`（源文件 L9211--L9983）：Using computers: CHEVIE and ChevLie
- `geck-v3.chapter.3.section.5`（源文件 L9984--L10566）：Introducing Chevalley groups
- `geck-v3.chapter.3.section.6`（源文件 L10567--L11014）：A first example: Groups of type $A_n-1$
- `geck-v3.chapter.3.section.7`（源文件 L11015--L11603）：The elements $n_i(xi)$ and $h_i(xi)$
### Chapter 4: General construction of Chevalley groups

- `geck-v3.chapter.4.section.1`（源文件 L11848--L12523）：The weight lattice of a representation
- `geck-v3.chapter.4.section.2`（源文件 L12524--L13276）：Minuscule weights
- `geck-v3.chapter.4.section.3`（源文件 L13277--L14117）：Highest weight modules
- `geck-v3.chapter.4.section.4`（源文件 L14118--L14952）：Admissible lattices in $cL$-modules
- `geck-v3.chapter.4.section.5`（源文件 L14953--L15833）：The elements $x_alpha(zeta;V,cB)$ in $G_K(V,cB)$
- `geck-v3.chapter.4.section.6`（源文件 L15834--L16712）：The diagonal and monomial subgroups
- `geck-v3.chapter.4.section.7`（源文件 L16713--L17174）：Chevalley groups of type $A_1$

### Appendix 与后置材料

- `geck-v3.appendix.A.section.1`：Generation of $SL_n(K)$
- `geck-v3.appendix.A.section.2`：Matsumoto's Lemma
- `geck-v3.backmatter.bibliography`：参考文献
- `geck-v3.backmatter.index`：索引

## 后续任务约定

1. 默认以 `geck-v3...` 的稳定 ID 指定教材位置，不使用“某个网页里大概讲过”的定位。
2. 引用正文时同时保留 `unit_id` 和 manifest 中的原始行号。
3. `.tex` 分片是规范文本；`.txt` 只是检索投影，不能替代公式核验。
4. GTM 009 用于经典有限维主线和习题顺序；Carter 用于有限型到仿射型扩展；Etingof 用于
   PBW、包络代数、李群背景与替代证明。
5. 若以后把 GTM 009 或 Carter 设为严格主书，必须先有用户合法持有的完整副本，并生成同等
   级别的 manifest、稳定分片和逐字节覆盖证明，不能只换 README 标题。

## 许可边界

Geck 的 arXiv source 可以完整下载和本地处理，但其 non-exclusive distribution license 不等于
允许本仓库重新发布改编后的整书。因此，完整正文由脚本在本地重建；仓库提交结构、哈希、
生成器和原创说明。详见[版权与许可](licensing.md)。
