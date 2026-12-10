# data/ — 发布版精简数据集

由 `_tools/build_publish_data.py` 从 `_data/` 原始采集结果裁剪生成，仅保留交付所需字段。

| 文件 | 内容 | 条数 |
|---|---|---|
| `tender_list.json` | 招标清单主数据（按项目） | 45 |
| `items.json` | 招标项明细（物料、数量、单价、总价、类目） | 30 |
| `documents.json` | 官方文档清单（类型、标题、发布日期、下载直链） | 120 |

字段命名与主表 Excel 一一对应；`pncp_id` 为巴西 PNCP 唯一采购编号，`pncp_page` / `items_api` / `download_url` 均为可直接打开的官方链接。

原始完整 API 响应（含全部冗余字段）保留在本地 `_data/`，未纳入仓库以控制体积。
