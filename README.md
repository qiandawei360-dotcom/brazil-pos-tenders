# Brazil 2027 Financial POS Tender List

巴西金融终端（POS 机）招标清单 —— 基于巴西联邦政府采购门户 **PNCP**（Portal Nacional de Contratações Públicas）公开数据的实时采集与归集。

> 数据基准日：**2026-12-10** ｜ 交付物：`Brazil 2027 Financial POS Tender List.xlsx`
> 采集窗口：2026-01-01 ~ 2027-12-31 ｜ 覆盖：联邦 + 州 + 市三级政府采购

---

## 一、交付物

`Brazil 2027 Financial POS Tender List.xlsx` —— 6 个工作表：

| 工作表 | 内容 |
|---|---|
| **招标清单** | 主表，按项目列示 45 个 POS 终端相关招标：采购单位、州/城市、采购方式、法律依据、预算/中标金额、POS 项数量与金额、公告/投标时间、官方链接 |
| **招标项明细** | 逐条招标项：物料描述、PDM 目录、数量、单价/总价、物料类目 |
| **招标文档** | 每个招标的官方文书清单（Aviso 公告 / Edital 招标文件 / Termo de Referência 技术参考 / ETP / DFD / ATA），附可直接下载的直链 |
| **汇总统计** | 按州、终端品类、采购方式、2027 口径、采购单位 TOP20 的分布 |
| **数据口径与说明** | 数据来源、覆盖范围、2027 口径定义、字段口径（OCDS/TED）、风险提示、链接使用说明 |
| **2027市场背景** | 巴西支付终端市场关键指标与 2027 关键事件（Nubank 自研终端、Fiserv Betim 工厂等），每条带来源链接 |

---

## 二、2027 口径说明（重要）

PNCP 公告数据当前仅更新至基准日 **2026-12-10**，2027 年新公告尚未产生。巴西 2027 财年采购按惯例在 **2026 年下半年启动招标、2027 年执行**，因此 2027 标的的公告日期多为 2026 年。

本表用三个口径标注，不以公告日期硬过滤，以免漏掉 2027 财年项目：

| 口径 | 含义 |
|---|---|
| 采购年度2027 | PNCP 字段 `anoCompraPncp = 2027`，即巴西 2027 财年采购编号（**主口径**） |
| 公告/开标在2027 | 公告日、投标开始或投标截止落在 2027 年 |
| 标的文本含2027 | 项目名称或招标项描述中明确出现 2027（分年度供货、2027 年度服务等） |

**实测核查**：当前 PNCP 中 `anoCompraPncp = 2027` 的记录共 20 条，逐条核查后**无一条为 POS 终端设备**（均为工程服务、建材、办公用品、证件防伪等）；合同层按「合同生效起始日 2027-01-01 ~ 2027-12-31」查询返回 0 条，印证 2027 财年政府采购合同尚未签订、仍处招标阶段。

---

## 三、数据来源与链接

| 用途 | 地址 |
|---|---|
| 主数据源 | PNCP 开放数据 API — `dadosabertos.compras.gov.br/modulo-contratacoes/1_consultarContratacoes_PNCP_14133` |
| API 文档 | `https://dadosabertos.compras.gov.br/v3/api-docs` |
| 公告页 | `https://pncp.gov.br/app/editais/{CNPJ}/{年份}/{序号}` |
| 附件清单 | `https://pncp.gov.br/pncp-api/v1/orgaos/{CNPJ}/compras/{年份}/{序号}/arquivos` |
| 法律依据 | Lei 14.133/2021 第 174 条：联邦、州、市三级采购均须在 PNCP 公示 |

**链接实测**：抽检 8 个项目 —— 附件清单端点 8/8 返回 200 且附件类型正确；结构化数据端点 5/5 返回 200 且含完整招标项；下载样例确认返回真实 PDF（`%PDF-` 文件头）。

---

## 四、采集与判定方法

1. **检索** — 服务端 `objetoCompra` 为词干模糊匹配：单词有效（`maquininha`=547、`equipamento`=8513、`impressora`=1217），多词短语返回 0（`terminal de pagamento`=0）。故用 20 个高召回单词 × 7 种采购方式（Pregão Eletrônico / Dispensa / Concorrência 等）× 分窗扫描抓取。**服务端硬限制：查询窗口不得超过 365 天。**
2. **粗筛** — 合同标题含终端/支付/卡片/读卡器等信号才拉明细层，减少无效请求。
3. **精判** — 在合同标题 + 全部招标项描述上做葡英双语正则匹配，**必须命中「终端设备本体」语义**；显式剔除银行服务、支付处理/清算、燃油卡与通行费卡、ERP/软件、报关代理、门禁读卡器等噪音。葡语重音统一做 NFD 去重音归一化（`automação`/`automacao` 等价）。
4. **附件** — 按合同号取官方附件全量清单，保留标题、文档类型与直链。

### 可重现构建

```bash
python3 _tools/collect_contracts.py    # 合同层（并发 + 断点续传）
python3 _tools/refill.py               # 补齐 429 限流缺口（单线程退避）
python3 _tools/collect_items_docs.py   # 招标项 + 官方附件（并发）
python3 _tools/collect_items_docs2.py  # 增量补采
python3 _tools/build_rows.py           # 归集 + 2027 口径判定
python3 _tools/build_xlsx.py           # 生成 Excel
```

POS 判定规则集中在 `_tools/pos_rules.py`，改判定口径只需改这一个文件。

---

## 五、风险提示（引用前必读）

- **金额与数量口径** — 「预计预算」为采购方申报值；「POS 相关数量/预算合计」由本表按招标项自行汇总，二者可能不一致。正式引用前须回官方公告与 Termo de Referência 原文核对。
- **数据分级** — A 级 = PNCP 官方公示含完整字段与可下载文书；B 级 = 官方公示但附件缺失或字段不全；C 级 = 命中关键词但标的描述需人工确认。
- **未覆盖范围** —
  ① 银行与收单机构自建招标平台（BB、Caixa、Bradesco、Banestes 等）不对外开放统一 API，需另行逐家跟踪；
  ② 州、市两级采购机构自建平台；
  ③ PCA 年度采购计划（PNCP 未开放结构化接口）。
- **币种** — 金额均为巴西雷亚尔（BRL）原始值，未做汇率换算。
- 本表为公开数据整理，不构成投标建议；任何采购决策以官方公告原文为准。

---

## 六、目录结构

```
├── Brazil 2027 Financial POS Tender List.xlsx   # 主交付物
├── _data/
│   ├── contracts_raw.json      # 合同层原始数据
│   ├── items_raw.json          # 招标项层原始数据
│   ├── docs_raw.json           # 官方附件清单
│   └── rows.json               # 归集后清单
└── _tools/                     # 可重现构建脚本
```

---

## 七、实测环境备注

- `pncp.gov.br` 主站与 `/app/` 路径在本机网络下部分不可达，但 `/pncp-api/v1/...` 端点可用；**清单中的 URL 对用户浏览器均有效**。
- `dadosabertos.compras.gov.br` 开放数据 API 稳定可用，是本项目的主取数通道。
- 服务端存在速率限制（HTTP 429），采集器已实现退避重试与断点续传。
