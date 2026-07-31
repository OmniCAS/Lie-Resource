# 按唯一主书推进

这条路线严格使用 Geck v3 的稳定 `unit_id`。其他教材只在“补充”列出现，不改变阅读顺序。
开始前先运行：

```bash
python scripts/build_main_book.py
python scripts/main_book.py verify
```

## 16 周主线

| 周 | Canonical units | 目标 | 补充但不替代主线 |
| ---: | --- | --- | --- |
| 1 | `geck-v3.chapter.1.section.1` | 非结合代数、李括号和基本例子 | GTM9 §1 |
| 2 | `geck-v3.chapter.1.section.2`--`.3` | 矩阵李代数、导子、可解与半单 | GTM9 §§2--3 |
| 3 | `geck-v3.chapter.1.section.4`--`.5` | 表示、Lie 定理 | Carter Chs. 1--2 |
| 4 | `geck-v3.chapter.1.section.6` | 经典李代数 | Carter Ch. 8 |
| 5 | `geck-v3.chapter.2.section.1`--`.2` | 权空间与 Cartan--Killing 型 | GTM9 Ch. II |
| 6 | `geck-v3.chapter.2.section.3` | Weyl 群 | Carter Ch. 5 |
| 7 | `geck-v3.chapter.2.section.4`--`.5` | 半单性与经典型重访 | GTM9 §§5--8 |
| 8 | `geck-v3.chapter.2.section.6`--`.7` | 整数结构常数与 canonical basis | GTM9 Ch. VII |
| 9 | `geck-v3.chapter.3.section.1` | 广义 Cartan 矩阵分类 | Carter Chs. 6, 15 |
| 10 | `geck-v3.chapter.3.section.2` | 有限根系 | GTM9 Ch. III |
| 11 | `geck-v3.chapter.3.section.3` | Kac--Moody 入口 | Carter Chs. 14--16 |
| 12 | `geck-v3.chapter.3.section.4`--`.5` | 计算工具与 Chevalley 群起点 | Etingof 的根系计算 |
| 13 | `geck-v3.chapter.3.section.6`--`.7` | A 型实例和标准生成元 | Carter Chs. 7--8 |
| 14 | `geck-v3.chapter.4.section.1`--`.2` | 权格与 minuscule 权 | Carter Ch. 13 |
| 15 | `geck-v3.chapter.4.section.3`--`.4` | 最高权模与 admissible lattices | GTM9 Ch. VI；Carter Ch. 10 |
| 16 | `geck-v3.chapter.4.section.5`--`.7` | Chevalley 群构造与 A1 | Carter Chs. 17--20 作为后续仿射路线 |

每章末尾还应读取对应的 `geck-v3.chapter.N.notes`；附录使用
`geck-v3.appendix.A.section.1` 和 `.2`。

## 每个单元的固定任务

1. 用 `main_book.py show <unit_id>` 读取精确 TeX；
2. 提取定义、命题、定理、例子和练习，但保留原始行号；
3. 写出本单元依赖的前序 `unit_id`；
4. 至少完成一个低秩或矩阵例子；
5. 若补充书与主书表述不同，记录差异，但主记录仍挂在 Geck `unit_id` 下；
6. 对公式或自动抽取有疑问时回到 `upstream/kliech25.tex` 核验。

## 仿射扩展

Geck Chapter 3 只提供 Kac--Moody 的入口。完成 16 周主线后，再按 Carter 的顺序进入：

1. Ch. 14：广义 Cartan 矩阵与 Kac--Moody 代数；
2. Ch. 15--16：仿射 GCM、Weyl 群和根系；
3. Ch. 17--18：仿射 Kac--Moody 与 loop algebra 实现；
4. Ch. 19--20：可对称化及仿射 Kac--Moody 表示。

这部分目前是 Carter 的章节级对照；只有在合法副本接入 corpus 后，才升级为逐节全文任务源。
