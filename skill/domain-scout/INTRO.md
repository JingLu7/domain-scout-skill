# domain-scout:从领域名到信息源地图

> 本文讲 domain-scout 这个 skill 解决什么问题、怎么工作、交付什么。仓库代码见 [github.com/JingLu7/domain-scout-skill](https://github.com/JingLu7/domain-scout-skill)。

## 背景

过去想要了解某一领域的知识,常用的方法是去浏览器检索搜集,或找该领域工作的师兄师姐去获取信息。在目前的 AI 时代,AI 对话在逐渐取代浏览器的检索,目前人们越来越多的去使用 AI 获取信息,但获取的信息是否真实、时效、有质量目前还要打一个问号。进一步,想快速知道该领域目前的研究方向、讨论热点、领头人物、企业发展等深度信息就不能只局限于几篇新闻,而是需要一个该领域的信息平台。

domain-scout skill(领域信息源发现)就是在这个背景下产生,它主要服务于——**垂直领域信息平台中信息源的获取**。

具体来说,domain-scout 是一个 Agent 插件,可以在任意支持 skill 以及 subagent 的 Agent 上使用,它用于自动化过去人工检索筛选信息源这一步骤。它有以下三个特征:

- **广度**:它返回六大板块——学术论文平台与关键论文、数据集与基准、领域重要人物、行业资讯、开源项目与技术社区、产业与组织,涵盖某一领域从学术到产业的全部信息源。
- **可追踪**:对于每一个源附带追踪入口。比如有 RSS 接口的附带对应的 url、领域人物附带社交帐号或 GitHub 主页、论文平台附带可复现检索方式。
- **准确**:除完整的报告外还附带两个结构化 json 文件,分别是唯一事实来源和决策日志。完整报告由唯一事实来源生成,决策日志记录使用哪些关键词做检索、哪些源入选并附带理由、异常记录。

## SKILL 介绍

项目文件中,`SKILL.md` 的原文描述如下:

> 领域信息源发现:输入一个领域,产出高质量"领域信息源地图"——学术论文平台与关键论文、数据集与基准、领域重要人物、行业资讯、开源项目与技术社区、产业与组织六大板块,每源附推荐理由与可持续追踪入口,并用少量真实内容样例验证源价值。Use when the user wants to map/understand a new field's information sources, asks for a curated source directory for a domain, or says "领域信息源"、"这个领域该关注谁"、"information source map". 不做情报挖掘、趋势总结、事件分析。

除上面描述外,`SKILL.md` 中也明令写明执行铁律:

1. **宁缺毋滥**:数量是目标值不是下限;不合格不入列;不足如实报告;绝不编造链接/订阅地址/论文/人物。
2. **一切条目要可落地**:每个 URL 真实可达;论文要能在数据库里查到(标题/作者/年份/venue);无法核实的动态不作为事实收录。
3. **状态词三分**:未找到 / 未验证 / 不适用,不得混用。403、429、登录墙、超时不得直接判"资源不存在"(标 WARN 与处置)。
4. **结构化数据是唯一事实来源**:先生成 `<domain>.json`,再生成 `<domain>.md`(报告由 json 生成);audit 文件记录决策,不存思维链。
5. **垂直源优先**;补充综合源必须说明关联性;中英双路检索都要有产出证据,但不强求中文条数(该域客观少则标注说明)。
6. **经典论文与历史高价值内容**不受近期时间窗限制,但保留时必须显式标注「经典/历史高价值」。
7. **职责边界**:不搜热点、不做趋势总结、不分析事件影响;不订阅、不推送、不监控(机制在、监控不在)。

## 执行链路

### 歧义门禁

歧义门禁和领域拆解两部分强耦合,门禁默认放行。输入明确领域,领域拆解无歧义则全流程正常执行,不暂停。门禁判定(gate=clear)落库在 json 文件的 `gate_decision` 字段。

若用户输出不明确,领域含有歧义,则暂停当前任务,并向用户呈现目前的歧义点和拆解方案。json 中记录 gate=needs_confirmation,`sub_directions`(细分方向)字段和 `ambiguities` 字段返回给用户列出歧义点和拆解方向,供用户选取。用户选取后 gate 字段状态追加、关键词等字段更新。

### 领域拆解

这一部分的内容直接决定后续任务的质量,后续的信息源获取全部是基于此阶段的产出。这一阶段产出 DomainPlan(一个结构化对象),共十一项字段(包含服务于门禁的 gate/ambiguities 和服务于后续任务的九个字段):

| 字段 | 内容 | 约束 |
|---|---|---|
| run_id | 本次运行唯一 ID | 三分交付件共享 |
| domain_name | 领域名原名 | 原用户输入 |
| domain_slug | 文件名 | 正则 |
| report_language | 报告语言 | 默认中文回复 |
| weight | 学术/产业权重 | 默认 0.5/0.5,和为 1 |
| keywords | 中英双路关键词矩阵 | 中英各 >=3,含同义词、缩写、细分术语 |
| sub_directions | 细分方向 | >=2,中英对照 |
| boundaries | 研究边界 | {includes: 纳入, excludes: 排除} |
| search_strategy | 检索路径+时间窗口 | {path: 默认建议走哪些搜索路径, windows: 检索时间窗口} |

DomainPlan 内的字段并不是互相独立的,存在内部的依赖关系。在领域定义锁定后,后续的关键词(`keywords`)、细分方向(`sub_directions`)分别从横向以及纵向展开。关键词铺的越全,后面的六个板块召回越全,获取的信息越多。

如果说关键词和细分方向决定"获取什么",那么研究边界(`boundaries`)和检索策略(`search_strategy`)决定"不获取什么"。研究边界中的 includes 为纳入判据,excludes 为排除项,它是后续 worker 的过滤器,如果候选源命中 excludes 则直接丢弃;检索策略中包含 paths 和 windows,paths 说明默认的检索路径,比如 OpenAlex、GitHub API、门户抓取、curl 直连等;windows 决定哪些时间窗口内的内容进行搜集——对于人物动态和资讯文章为近 3 个月,对于产业动态和会议抓取窗口为 6 个月;对于历史高价值内容通过 classic_exempt 字段豁免时间窗。

最后填 gate 字段,如果定义清晰、方向统一则 gate 为 clear,ambiguities 省略直跑;相反则 gate 为 needs_confirmation,ambiguities 列出歧义点,具体过程见「歧义门禁」一节。

### 六个并行 Worker

该阶段启动六个 Worker 并行执行,分别是学术论文平台与关键论文、数据集与基准、领域重要人物、行业资讯、开源项目与技术社区、产业与组织六个板块。依赖上一节「领域拆解」产出的 DomainPlan,输出六份结构化文档汇入「聚合&验证」。

每个 worker 有四个步骤:任务书 -> 检索 -> 核验 -> 结构化交接,六板块同构,下面以板块 1 为例说明:

1. **拿 brief**:`01-papers.md` ~ `06-industry.md` 六份任务书,每份说明交付目标(如论文板块说明最少交付论文平台 2~4 个,关键论文 3~5 篇)、必查渠道(如 OpenAlex、arXiv、Semantic Scholar)、核验要求、条目要点、输出要求。
2. **按 DomainPlan 检索**:用 keywords、sub_directions 作为检索关键词,用 boundaries 判定是否入列,用 search_strategy 筛选检索窗口。
3. **边找边验**:brief 中明确每篇入选的论文要按标题在 OpenAlex/Semantic Scholar/Crossref 中查存在性;若查不到则不入选并说明原因(记 rejected 和 reason)。
4. **结构化输出**:只返回符合 `worker-result.schema.json` 的结果,其余无关内容不回传,schema 封死字段。

该阶段返回符合 `worker-result.schema.json` 的 `w1.json`~`w6.json` 六个结构化文件,其中核心结构主要是下面五个字段:

| 字段 | 作用 |
|---|---|
| status | ok / empty / degraded(degraded=部分未验证或受限) |
| entries | 入选条目:name / url / intro(说明) / representative_content(样例) / reason(理由) / access(追踪入口) / evidence(url 证据) / verification |
| empty_statement | status=empty 时必填内容:result(未找到/未验证/不适用) / search_methods_tried(已试方法) / closest_alternative(最接近替代) / limits(局限) |
| candidates_rejected | 淘汰候选及理由(用于审计) |
| audit | queries(实际检索) / sources_used / counts(数量) / anomalies(反爬、限速、超时、登录墙说明) |

**上下文控制是这里的核心纪律**:worker 只返回 schema 结果 + url 证据。六份 json 各自独立,作为下一阶段的交接物,工作产物留在 `.runs/` 目录不进入主流程。

### 聚合&验证

这一阶段把六份 json 变成三份交付物——`report.md`(完整报告)、`report.json`(结构化报告文件)、`audit.json`(日志文件),由四个脚本接力完成:

- **合并脚本**(`aggregate.py`)读取六份 json 文件,输出 `report.json` + `audit.json`,report.json 按照 `report.schema.json` 占位,audit.json 按照 `audit.schema.json` 占位;生成第 0 章(领域概览)和第 7 章(持续追踪清单),产出两份 json,服务于后续步骤。但该脚本在生成第 0 章部分存在硬编码的问题。
- **核验脚本**分为 url 可达测试和论文数据核验。url 批量脚本(`check_links.py`)会对 json 文件中每一条 url 进行测试,状态分为三类:PASS / WARN / FAIL;论文核验脚本(`check_papers.py`)会收集板块 1 与所有带论文 title/arXiv/DOI 的链接内容,在 OpenAlex 平台用 title.search 进行核验,如果内容存在则回填存在性。失败标记 NOT_CHECKED,不存在则 FAIL。
- **回填脚本**(`backfill_check.py`)对核验脚本产生的 `links.json` 和 `papers.json` 的统计和结论写入到 `report.json` 和 `audit.json`,生成第 8 章(自检结果),检索日志进 `audit.json`。全流程以 schema 统一输出,确保结构干净统一。
- **渲染脚本**(`render_md.py`)按照 `report-template.md` 模板,从回填后的 json 渲染 md 第 0-8 章内容。json 是唯一的事实来源,md 是渲染产物,人不手改 md,全链路防止 LLM 幻觉。

### 交付

最终的交付文档受三方约束——DESIGN 落盘契约、json 格式契约、SKILL 铁律。

json 格式已由「聚合&验证」中合并脚本钉死并由渲染脚本渲染至约定的内容。DESIGN 约束报告骨架(第 0-8 章结构),以及统一五段式模板——平台/源、介绍、代表性内容、推荐理由、访问入口。SKILL 约束 md 行为纪律,见「SKILL 介绍」一节。

五段式模板见下:

```
1. 学术论文平台与关键论文
目标:平台 2~4 个;关键论文板块合计 3~5 篇(板块级总量,不按平台分别计算;标注发现平台)。经典论文不受时间窗限制,保留时标注。

1.1 {平台名}
① 源:{平台名} — {url}
② 介绍:{覆盖范围/检索特点/主要用途}
③ 代表性内容(发现于该平台):
《{论文标题}》 {作者}({年份})· {venue} — {链接}
推荐:{一句话推荐理由}
④ 推荐理由:{为何该领域值得长期关注该平台}
⑤ 访问入口:{直达} | 追踪:{track_hint}(类型:{subscribable|followable|re-searchable|manual})
{……平台 2..N}

1.N 关键论文(板块合计 {n} 篇 / 目标 3~5)
#    论文    作者    年份    链接    推荐理由
{状态为 empty 时,替换本板块正文为四要素:检索结果(未找到/未验证/不适用)+ 已尝试检索方式 + 最接近替代源 + 检索局限}
```

## 示例

完整测试输出见仓库 `source-maps/embodied-ai.md`(具身智能域验收报告,528 行)及配套 `embodied-ai.json` / `embodied-ai.audit.json`。链接自检:共 134 条,PASS 125 / WARN 9 / FAIL 0;论文元数据核验:28 项,异常 0 项。