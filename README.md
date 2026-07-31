<div align="center">
  <a href="https://github.com/OmniCAS/Lie-Resource/actions/workflows/ci.yml">
    <img src="https://github.com/OmniCAS/Lie-Resource/actions/workflows/ci.yml/badge.svg" alt="CI" />
  </a>
</div>

<div align="center">

[English](README.en.md) | [简体中文](README.md)

</div>

# Lie Resource

Lie Resource 提供一套**实际可读取、可拆分、可检索、可验证**的李理论教材语料，而不是
Awesome 风格的链接清单。

## Canonical textbook

当前唯一主书是 Meinolf Geck 的 *A Course on Lie Algebras and Chevalley Groups*，固定到
arXiv `2404.11472v3`。它从非结合代数和矩阵李代数出发，沿着可解/半单结构、根系、
Weyl 群、最高权表示推进到 Chevalley 群，并提供 Kac--Moody 理论的入口。

本仓库已验证完整源码：

| 原始 TeX | 主章 | 正式小节 | 稳定单元 | 完整性 |
| ---: | ---: | ---: | ---: | --- |
| 949,527 bytes / 18,531 行 | 4 | 29 | 43 | 分片重建 SHA-256 与原文完全一致 |

完整结构和所有 `unit_id` 见 [`docs/main-book.md`](docs/main-book.md) 与
[`data/main-book-manifest.json`](data/main-book-manifest.json)。

## 一条命令得到完整文本

```bash
git clone https://github.com/OmniCAS/Lie-Resource.git
cd Lie-Resource
python -m pip install -e ".[docs]"
python scripts/build_main_book.py
python scripts/main_book.py verify
```

产物位于 `downloads/main-book/geck-v3/`：

- `upstream/kliech25.tex`：完整上游 TeX；
- `units/tex/`：43 个结构化精确 TeX 单元（含前言、章/节、章末注、附录和后置材料）；
- `units/text/`：可搜索的去注释投影；
- `manifest.json`：稳定 ID、标题、原始行号、字节范围和 SHA-256。

## 直接读取与搜索

```bash
python scripts/main_book.py list --chapter 4
python scripts/main_book.py show geck-v3.chapter.4.section.3
python scripts/main_book.py path geck-v3.chapter.4.section.3
python scripts/main_book.py search "highest weight" --limit 20
```

所有后续任务默认严格按 Geck 的 `unit_id` 顺序推进。其他教材不改变主线：

- Humphreys GTM 9：经典有限维路线与习题对照；
- Roger W. Carter, *Lie Algebras of Finite and Affine Type*：有限型到仿射型扩展；
- Etingof：包络代数、PBW、李群背景与替代证明。

## 其他入口

| 目标 | 文档 |
| --- | --- |
| 查看唯一主书和全部单元 | [`docs/main-book.md`](docs/main-book.md) |
| 按主书安排学习 | [`docs/learning-path.md`](docs/learning-path.md) |
| 对照 GTM 9 / Carter / Etingof | [`docs/source-alignment.md`](docs/source-alignment.md) |
| 接入合法持有的 PDF | [`docs/text-processing.md`](docs/text-processing.md) |
| 查看资源和许可状态 | [`data/resources.yaml`](data/resources.yaml) |

## 版权边界

公开仓库提交可复现生成器、结构 manifest、哈希和原创说明。第三方完整 TeX 在本地按官方
source 重建，不被本仓库 MIT 许可证重新授权，也不会被误当成可公开镜像的内容。详见
[`docs/licensing.md`](docs/licensing.md)。
