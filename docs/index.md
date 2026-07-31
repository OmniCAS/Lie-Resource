# Lie Resource

Lie Resource 的第一入口不是书单，而是[唯一主书](main-book.md)：Meinolf Geck 的
*A Course on Lie Algebras and Chevalley Groups* 完整 TeX corpus。

## 现在可以直接做什么

```bash
python scripts/build_main_book.py
python scripts/main_book.py verify
python scripts/main_book.py list
python scripts/main_book.py show geck-v3.chapter.1.section.1
```

构建结果含完整上游 TeX、43 个结构化 TeX 单元（含前后置材料）、检索投影和机器
manifest。所有分片按 manifest 顺序拼接后与上游源码逐字节相同。

## 使用顺序

1. 从[主书与完整语料](main-book.md)确认 canonical `unit_id`；
2. 按[学习路线](learning-path.md)逐节推进；
3. 需要经典对照或仿射扩展时查看[教材对齐](source-alignment.md)；
4. 用[概念图](concept-map.md)与[中英术语表](glossary.md)辅助检索；
5. 接入自己合法持有的 GTM 9/Carter PDF 时采用[文档处理流程](text-processing.md)。

## 教材角色

- **Geck v3**：唯一机器可读主线，决定后续任务顺序和定位；
- **Humphreys GTM 9**：经典有限维李代数及表示论对照；
- **Roger W. Carter**：有限型、仿射 Kac--Moody 与表示的后续扩展；
- **Etingof**：包络代数、PBW、李群背景和替代证明。

公开仓库不重新发布许可不允许镜像的第三方全文。完整第三方 TeX 由固定哈希的官方 source
在本地重建；详情见[版权与许可](licensing.md)。
