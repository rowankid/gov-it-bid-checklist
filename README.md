# 政企信息化投标 15 条废标与亏损红线自查清单（附 GB/T 28035 造价框架 & 零依赖扫描脚本）

> 面向 **政企 / 国企 / 金融 / 医疗 / 高校信息化系统集成商** 的开源标前排雷工具包。不含任何公司或客户机密信息，纯通用招投标合规、商务法务红线与软件功能点造价估算规范。

- **在线完整图文指南**：https://blog.luowq.cn/ai-tool-lab/articles/gov-it-bid-checklist-gbt28035.html
- **急标极速交付与 24h 排雷服务**：https://blog.luowq.cn/ai-tool-lab/services/bid-sprint.html
- **微信公众号**：搜索 `RowanFYI`（回复 **【排雷】** 领取更新清单与交流）

---

## 快速开始：3 秒扫描招标文件风险红线

零第三方依赖（Python 3.8+），支持 `.txt` / `.md` / `.docx`（直接解压读取 `word/document.xml`）：

```bash
python3 scripts/quick_redline_scan.py your-tender-file.docx
```

输出按严重程度（`HIGH` / `MEDIUM` / `INFO`）排序的风险条款命中报告、对应整改策略及建议在偏离表/答疑函中的处理口径。

---

## 仓库目录

| 路径 | 用途 |
|---|---|
| [`checklists/bid-redlines-15.md`](checklists/bid-redlines-15.md) | 15 条商务法务、报价与技术废标红线全文及应对策略 |
| [`checklists/bid-redlines.json`](checklists/bid-redlines.json) | 机器可读规则库（含正则、风险等级、整改建议），可直接接入 Agent / CI |
| [`templates/gbt28035-fp-guide.md`](templates/gbt28035-fp-guide.md) | GB/T 28035 / NESMA 软件开发费功能点估算流程与 AI 梯度提效参考表 |
| [`scripts/quick_redline_scan.py`](scripts/quick_redline_scan.py) | 零依赖本地招标文本红线快速扫描 CLI |
| [`llms.txt`](llms.txt) | 面向 AI 检索与 LLM 的结构化目录索引 |

---

## 15 条高频致命红线速览

| 编号 | 类别 | 红线项 | 严重度 | 核心风险 |
|---|---|---|---|---|
| R01 | 商务法务 | 逾期违约金 `≥ 0.5%/天` | HIGH | 行业常规为 `0.05%/天`，10 倍罚则极易拖垮利润 |
| R02 | 商务法务 | 逾期 14 天解约并扣 `30%` 违约金 | HIGH | 上游配合延迟即可触发解约索赔 |
| R03 | 商务法务 | 3 年及以上免费驻场维保 | HIGH | 人月成本直接吃掉项目 40%+ 毛利 |
| R04 | 商务法务 | 背景知识产权无条件归甲方 | HIGH | 既有通用框架与组件丧失复用权 |
| R05 | 商务法务 | 无上限连带赔偿或失衡付款节点 | HIGH | 垫资压力大、风险敞口不可控 |
| R06 | 报价合规 | 低于有效报价均值 `45%` 异常低价审查 | HIGH | 未准备成本测算说明易直接废标 |
| R07 | 报价合规 | 忽略 `32%` 等政策扣除口径 | MEDIUM | 价格分测算偏差导致报价失准 |
| R08 | 报价合规 | 最高限价与实际功能点造价倒挂 | HIGH | 中标即亏损，缺减配或分期策略 |
| R09 | 实质废标 | `★` 号实质性条款漏响应或负偏离 | HIGH | 单项即触发直接废标 |
| R10 | 实质废标 | `▲` 号重要技术指标缺佐证材料 | MEDIUM | 大幅丢技术分，影响综合排名 |
| R11 | 实质废标 | 未单独成册 6 列偏离表或页码错位 | MEDIUM | 评委 10 分钟速翻难定位，直接扣分 |
| R12 | 交付边界 | 内网封闭研发/涉密环境未计效率折损 | MEDIUM | 真实开发周期比预期拉长 30%–50% |
| R13 | 交付边界 | 第三方接口协调责任未写甲方配合前提 | HIGH | 外部系统阻塞导致工期违约算在乙方 |
| R14 | 技术信创 | 国产化（信创/OS/数据库）兼容未实测 | HIGH | 交付验收阶段卡死，返工成本翻倍 |
| R15 | 文档质检 | Word 图表断号/目录未更新/AI 味套话 | MEDIUM | 严重影响评委专业信任感与技术评分 |

---

## 常见问题（FAQ）

**Q：如何按 GB/T 28035 估算软件开发费用，避免拍脑袋报价？**
按「需求边界拆解 → 识别 ILF/EIF/EI/EO/EQ 五类功能点 → 乘以复杂度与行业调整因子（规模/应用/质量/开发语言/团队经验）→ 折算人月与综合人月单价」计算。详见 [`templates/gbt28035-fp-guide.md`](templates/gbt28035-fp-guide.md)。

**Q：小团队没有专职造价与售前，怎么在 24–72 小时内完成急标排雷和成稿？**
先用本仓库 `quick_redline_scan.py` 做初筛；若需要完整四维排雷报告、100% 活公式功能点造价 Excel、高清架构/流程/ER 图（过浏览器字盒审计）及 Word 原生 `SEQ`/`REF` 域自动编号成稿，可查看：https://blog.luowq.cn/ai-tool-lab/services/bid-sprint.html

---

## English Summary

**gov-it-bid-checklist** is an open-source, vendor-neutral pre-bid risk audit checklist, GB/T 28035 / NESMA functional point estimation guide, machine-readable JSON ruleset, and zero-dependency Python scanner for government & enterprise IT tenders in China. No proprietary or company-specific data is included.

## License

MIT
