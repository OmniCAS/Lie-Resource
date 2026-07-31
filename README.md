<div align="center">
  <a href="https://github.com/OmniCAS/Lie-Resource/actions/workflows/ci.yml">
    <img src="https://github.com/OmniCAS/Lie-Resource/actions/workflows/ci.yml/badge.svg" alt="CI" />
  </a>
</div>

<div align="center">

[English](README.en.md) | [简体中文](README.md)

</div>

# Lie Resource

Lie Resource 是 OmniCAS 的李理论学习与资料整理仓库，围绕 Humphreys 的
*Introduction to Lie Algebras and Representation Theory*（Springer GTM 9）建立一条
可核验、可计算、适合后续知识抽取的学习路线。

仓库包含：

- GTM 009 的书目信息、章节地图和版权状态说明；
- 李代数、半单结构、根系、最高权表示和 Chevalley 理论的原创提要；
- Etingof、Geck、Hall、Milne 等公开或作者发布资料的分级索引；
- GTM 009 与开放教材之间的章节对齐；
- 可供程序读取的资源、概念和定理 YAML；
- PDF/OCR/TeX/Markdown 的本地处理与质量检查流程。

## 快速入口

| 目标 | 文档 |
| --- | --- |
| 了解 GTM 009 | [`docs/gtm009.md`](docs/gtm009.md) |
| 安排学习顺序 | [`docs/learning-path.md`](docs/learning-path.md) |
| 浏览理论主线 | [`docs/concept-map.md`](docs/concept-map.md) |
| 查找开放 PDF/TeX/HTML | [`docs/open-resources.md`](docs/open-resources.md) |
| 做文本与知识抽取 | [`docs/text-processing.md`](docs/text-processing.md) |
| 读取结构化数据 | [`data/`](data/) |

## 本地构建

```bash
git clone https://github.com/OmniCAS/Lie-Resource.git
cd Lie-Resource
python -m pip install -e ".[docs]"
python -m unittest discover -s tests
python scripts/validate_data.py
mkdocs serve
```

## 版权边界

本仓库不镜像 GTM 009 或其他受版权保护教材的全文 PDF/OCR/TeX。MIT 许可证只适用于
本仓库原创的代码、元数据和文字整理；第三方资料仍受各自许可约束。详见
[`docs/licensing.md`](docs/licensing.md)。
