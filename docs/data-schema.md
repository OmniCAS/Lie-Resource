# 数据模式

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

## 校验

```bash
python scripts/validate_data.py
```

加 `--check-urls` 可对规范 URL 做在线探测；该模式可能受站点限流影响，不在 CI 中运行。
