# domain-scout 使用说明与常见问题

本文回答三个问题:怎么装、怎么用、遇到异常状态怎么办。设计原理见 [INTRO.md](INTRO.md),冻结规格见 [docs/DESIGN.md](DESIGN.md)。

## 安装

**方式一(推荐):让 Agent 直接装。** 在 Claude Code、Codex 等支持 agent skill 安装的工具里,直接说:

> 帮我安装这个 skill:https://github.com/JingLu7/domain-scout-skill

**方式二:手动。**

1. 把本仓库 `skill/domain-scout/` 整个目录(含 `SKILL.md`、`references/`、`scripts/`)复制到你的 Agent 的 skills 目录。任意支持 skill + subagent 的 Agent 都可以用,skill 本体不绑定具体实现;
2. 无需安装依赖:六个脚本只用 Python 标准库(urllib、json、concurrent.futures),核验脚本出网访问 OpenAlex / Crossref / arXiv 的公开 API,免 key;
3. 确认 Agent 能并行派发 subagent(六个 worker 并行是链路设计的一部分,串行执行也能跑,只是慢)。

## 使用

对 Agent 说领域名即可,触发语不限:

- "帮我做具身智能领域的信息源地图"
- "LLM 系统这个领域该关注谁"
- "map information sources for biomedical AI"

Agent 触发 skill 后的执行链路:歧义门禁 -> 领域拆解(DomainPlan) -> 六个并行 worker -> 聚合&验证 -> 渲染交付。全程约一次人工确认(仅当领域有歧义时),其余自动。

### 输入输出

| 项 | 说明 |
|---|---|
| 输入 | 一个领域名(可选:学术/产业权重、报告语言) |
| 歧义时 | Agent 暂停,列出歧义点与拆解方案等你确认;确认一次后不再重复问 |
| 交付物 | `<domain>.md`(完整报告,第 0-8 章)、`<domain>.json`(唯一事实来源)、`<domain>.audit.json`(决策日志),三者共享 run_id |
| 落盘位置 | 默认 `source-maps/` 目录;中间产物(w1~w6.json、链接/论文核验结果)留在 `.runs/<run_id>/`,不进主流程 |

### 脚本手动跑(可选)

正常使用时脚本由 Agent 按链路调用;需要手动复跑核验时用:

```bash
# 链接可达性(输入:每行一个 url 的 txt;输出:json 结果列表)
python3 scripts/check_links.py urls.txt
# 论文存在性核验(OpenAlex title.search)
python3 scripts/check_papers.py papers-in.json
# 聚合(六份 worker json -> report.json + audit.json)
python3 scripts/aggregate.py <run_dir> <run_id> <domain_name> <domain_slug>
# 渲染(report.json -> md)
python3 scripts/render_md.py <report.json> <output.md>
```

## 常见问题

**Q:领域名取得太泛会怎样?**
例如只说"机器人"。skill 有歧义门禁:Planner 会先做领域拆解(人形/工业/协作等细分方向),把拆解方案摆出来暂停一次等你确认,确认后全流程直跑,不再重复确认。门禁判定记录在 json 的 `gate_decision` 字段(clear / needs_confirmation)。

**Q:六个板块都一定能凑齐数量目标吗?**
不能,也不应该。数量是目标值不是下限:宁缺毋滥,不合格不入列,不足如实报告。某板块确实空,会以 empty_statement 交付四要素:检索结果(未找到/未验证/不适用)+ 已尝试检索方式 + 最接近替代源 + 检索局限,绝不编造条目凑数。

**Q:报告里的链接打不开、或返回 403/429,算不算质量问题?**
不算"资源不存在"。状态词三分是铁律:未找到 / 未验证 / 不适用不得混用。403、429、登录墙、超时一律标 WARN 并记录处置,不直接判死;只有双查都失败且确认无替代入口才影响收录。验收域样例的自检结果:134 条链接,125 PASS / 9 WARN / 0 FAIL。

**Q:某篇论文在 OpenAlex 查不到,会被收录吗?**
不会。每篇入选论文必须按标题在 OpenAlex/S2/Crossref 查存在性并回填 title/author/year/venue 原文,不允许凭记忆写元数据;查不到则不入选,记入 candidates_rejected 并附 reason。核验失败(如 API 限速)标 NOT_CHECKED,不标 FAIL。

**Q:为什么交付三个文件而不是一个报告?**
json 是唯一事实来源,md 是渲染产物,人不手改 md——全链路防 LLM 幻觉。`<domain>.json` 是结构化数据(供程序消费),`<domain>.audit.json` 是决策日志(记录用了哪些关键词、哪些源入选/淘汰及理由、异常处置),`<domain>.md` 由前者渲染,保证报告与数据永远一致。

**Q:搜索工具(web_search/web_fetch)不可用时还能跑吗?**
能,但会降级并留痕。skill 的检索栈按可用性回退:结构化 API(OpenAlex/Crossref/arXiv/GitHub,免 key)是主力通道;搜索通道不可用时,必须显式记录到 audit 的 anomalies,并加大结构化 API 与门户直抓的覆盖,不得静默放弃某一路。中英双路检索中若中文路无可用通道,同样记录在案,不强求中文条数。

**Q:同域复跑会怎样?会生成新版本文件吗?**
默认更新覆盖 `source-maps/` 下同名三件套,不新建版本。run_id 每次运行唯一,审计可追溯。

**Q:它会不会顺手做趋势总结或热点分析?**
不会,职责边界是铁律之一:不搜热点、不做趋势总结、不分析事件影响;不订阅、不推送、不监控(机制在、监控不在)。想要深研某个具体问题用 research 类任务,想要近 30 天社交舆情用 last30days 类任务。

**Q:跑一次大概多久、烧多少上下文?**
未找到 / 未验证:当前没有多域运行数据支撑,验收域(具身智能)单轮为一次性执行,时长未计时。已知的上下文纪律是:六个 worker 只回传 schema 结构化结果与 url 证据,不回传搜索全文,工作产物留在 `.runs/` 不进主流程——这是为控制主上下文设计的。

## 已知遗留(截至 v1)

- worker 写纪律铁律与 canonical-title 规则尚未写进 `SKILL.md` 与六份 brief;
- 3-run 结构性 QA 未启动,`eval/` 为空;
- 聚合脚本(`aggregate.py`)第 0 章生成存在硬编码;
- `.runs/` 与 `tmp_qa/` 中间产物未纳管,gitignore 策略待定。