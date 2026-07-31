# 版权与许可

## 仓库自身

本仓库原创的代码、资源元数据和文字整理采用 MIT 许可证。对外部材料的标题、链接和
书目信息进行汇总，不改变外部材料原有的版权状态。

## 三个必须区分的状态

1. **Free to read**：可以在线阅读或下载，不代表可以再发布。
2. **Source available**：能下载 TeX/source archive，不代表采用开源许可证。
3. **Redistributable**：许可证明确允许在相应条件下复制或改编。

arXiv 的默认 non-exclusive distribution license 允许 arXiv 分发投稿，但不能简单解释成
“任何人都可以任意再许可或重发源码”。2004 年以前的旧投稿还可能使用
`assumed-1991-2003` 许可标记；应以每个摘要页的 `view license` 为准。

同一作者的不同发布渠道必须分开记权利状态。例如，Etingof 的 arXiv TeX 使用 arXiv
分发许可，而 MIT OCW 课程材料另用 CC BY-NC-SA 4.0；后者不能反向给 arXiv source 授权。

## Canonical Geck corpus

仓库固定 Geck v3 的 source URL 和 SHA-256，并提供一键本地构建。公开提交的是生成器、
结构 manifest、标题、行号和哈希；完整 `kliech25.tex` 与分片留在 Git 忽略的
`downloads/main-book/geck-v3/`。这使资源可实际使用，同时不把 arXiv 的分发许可误写成
本仓库有权公开镜像或重新许可全文。

## GTM 009

GTM 009 仍受 Springer 版权保护。官方电子书是购买或机构订阅内容；网络上的非官方扫描
或整书 OCR/LaTeX 没有明确授权时，不应提交到 public 仓库。本仓库只保存：

- 官方书目和购买/机构访问入口；
- 官方勘误入口；
- 原创章节摘要与概念映射；
- 对合法取得副本进行本地处理的脚本和方法。

Roger W. Carter 的 *Lie Algebras of Finite and Affine Type* 同样是 Cambridge 版权教材。
仓库可以提交官方目录衍生的章节元数据和本地处理工具，但不能提交未经授权的整书 PDF、
OCR 或 TeX。用户合法持有的副本可接入本地 corpus。

## 提交第三方材料前

- 阅读具体版本的许可证，而不是只看仓库是否 public；
- 保存作者、版本、来源 URL、访问日期和许可证 URL；
- 满足署名、相同方式共享、非商业等条件；
- 无许可证时默认“保留所有权利”，只提交链接和原创说明；
- 不要把 `downloads/` 或 `vendor/` 中的内容强制加入 Git。

本页面不是法律意见；有再发布需求时应咨询权利人或专业人士。
