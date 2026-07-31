# 文档与知识处理

目标不是得到一个“看起来像原书”的大文件，而是建立可以回到原页核验的结构化语料。

## 0. 先确认权利

只处理自己合法取得或许可允许处理的副本。不要把受版权保护的整书 PDF、OCR 或 TeX
推送到 public 仓库；不要在未检查服务条款前把整本书上传给云端 OCR/LLM。

## 1. 先构建 canonical textbook

Geck v3 是固定主书；不需要手动下载或猜 archive 结构：

```bash
python scripts/build_main_book.py
python scripts/main_book.py verify
```

该命令会校验固定 archive SHA-256，拒绝符号链接和目录穿越，安全提取完整 source，并生成
43 个结构化 TeX 单元（含前后置材料）、检索投影和 manifest。所有 TeX 单元必须能够
逐字节重建原始 `kliech25.tex`，否则构建失败。

其他 arXiv source 仍可单独下载：

```bash
python scripts/fetch_arxiv_source.py --list
python scripts/fetch_arxiv_source.py --id etingof-lie-groups-lie-algebras
```

下载器保存来源、许可、文件大小和 SHA-256；除 canonical 构建器外，不会自动解压 archive。

## 2. 为 PDF 建立无损基线

先从 PDF 原有文本层抽取页面文本，保留页码。即使公式质量较差，这一层也适合做覆盖率和
段落顺序基线。

```python
from pathlib import Path
import fitz

pdf = fitz.open("book.pdf")
out = Path("downloads/baseline")
out.mkdir(parents=True, exist_ok=True)

for page_no, page in enumerate(pdf, start=1):
    text = page.get_text("text", sort=True)
    (out / f"page-{page_no:04d}.txt").write_text(text, encoding="utf-8")
```

## 3. 数学 OCR：先小样本评测

### Marker

```bash
python -m venv .venv
source .venv/bin/activate
pip install marker-pdf

marker_single book.pdf \
  --mode balanced \
  --page_range "40-49" \
  --output_format markdown \
  --paginate_output \
  --output_dir downloads/marker-sample
```

数学文档不要在没有比较的情况下使用 CPU/MPS 默认的 fast 模式。若 PDF 自带 OCR 污染
严重，可另跑一份加 `--strip_existing_ocr` 的样本，但不要直接覆盖基线。

### MinerU

```bash
pip install uv
uv pip install -U "mineru[all]"
mineru -p book.pdf -o downloads/mineru-sample -b pipeline
```

对同一组页面比较后再选择全书引擎。

## 4. 推荐的规范层

```text
corpus/
  manifest.yaml              # 版本、哈希、来源、许可和处理参数
  pages/                     # 一页一文件，保留原始定位
  chapters/                  # 清洗后的章节 Markdown
  records/
    definitions.jsonl
    theorems.jsonl
    examples.jsonl
    exercises.jsonl
  media/                     # 图表及来源页映射
  qa/                        # 抽样核验和差异报告
```

一条知识记录至少包含：稳定 ID、类型、中英文标题、原书章节与页码、Markdown 正文、LaTeX
公式、前置概念和处理置信度。

## 5. 质量检查

至少在以下页面类型各抽样 2 页：

- 纯正文和定义；
- 多行公式；
- 根系/Dynkin 图；
- 定理与长证明；
- 习题列表；
- 索引和参考文献。

建议记录：字符覆盖率、公式逐项正确率、标题层级、阅读顺序、页码映射、图像引用完整性和
不可识别字符。公式正确性必须回看原页，不能只看 LaTeX 是否可编译。

## 6. Markdown 与 TeX

对知识抽取，Markdown/JSONL 应是规范数据；TeX 是公式和排版层。需要生成可编译草稿时可用：

```bash
pandoc book.md \
  --from=markdown+tex_math_dollars \
  --to=latex \
  --standalone \
  -o book.tex
```

自动生成结果仍需补充 `\label`、`\ref`、定理环境和宏定义，不能视为出版社原始源码。
