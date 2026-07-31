# 数据模式

## `data/mainline.yaml`

声明仓库唯一 canonical textbook、固定版本、上游源码 URL、archive SHA-256、构建命令、
输出位置和补充教材角色。后续任务必须先读取这个文件，不能从资源列表自行挑另一套主线。

## `data/main-book-manifest.json`

由 `scripts/build_main_book.py` 从完整上游 TeX 生成，记录每个单元的：

- 稳定 `unit_id` 和顺序；
- 类型、章/节、TeX 标题和原始 `label`；
- 原始行、字符和字节范围；
- 单元 SHA-256、精确 TeX 路径和检索投影路径；
- 全书重建哈希和完整覆盖证明。

## `data/resources.yaml`

每个资源包含：

- `id`：稳定、小写、连字符分隔的标识；
- `title`、`authors`、`year`、`kind`；
- `topics`：与 `data/concepts.yaml` 对齐的主题标签；
- `urls`：官方页面、PDF、HTML、源码和许可地址；
- `access`：`subscription`、`author-posted`、`open-read` 等；
- `source`：是否提供源码、下载器类型、归档格式和入口文件；
- `reuse`：明确许可、仅 arXiv 分发许可、未声明许可等；
- `notes`：不能从字段直接表达的限制。

## `data/concepts.yaml`

每个概念包含中英文名称、类别、简短说明和 `prerequisites`。校验脚本会检查：

- ID 唯一；
- 前置概念存在；
- 概念依赖图无环。

## `data/theorems.yaml`

每个定理记录标准化名称、简述、所需概念和 GTM9 定位。简述用于索引而不是代替教材证明。

## `data/gtm009-outline.yaml`

记录公开书目信息、七章结构、页码和主要小节，用于章节对齐和学习进度工具。

## `data/carter-outline.yaml`

根据 Cambridge 官方目录记录 Carter 的 21 章和附录，用于有限型到仿射型的章节级扩展。
它是目录元数据，不包含受版权保护的正文。

## 校验

```bash
python scripts/validate_data.py
```

加 `--check-urls` 可对规范 URL 做在线探测；该模式可能受站点限流影响，不在 CI 中运行。
