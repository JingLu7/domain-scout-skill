# domain-scout-skill

从领域名到信息源地图。

domain-scout 是一个领域信息源发现 skill:输入一个领域名,产出高质量"领域信息源地图"——学术论文平台与关键论文、数据集与基准、领域重要人物、行业资讯、开源项目与技术社区、产业与组织六大板块,每源附推荐理由与可持续追踪入口。

**它只解决一个问题**:垂直领域信息平台中信息源的获取。不做情报挖掘、趋势总结、事件分析(那是独立任务)。

## 三个特征

| 特征 | 含义 |
|---|---|
| 广度 | 六大板块,覆盖某一领域从学术到产业的全部信息源 |
| 可追踪 | 每个源附带追踪入口:RSS url、社交账号、GitHub 主页、可复现检索式 |
| 准确 | 报告由结构化 json 生成;决策日志记录检索关键词、入选理由、异常 |

## 目录结构

```
skill/domain-scout/
├── SKILL.md                 # skill 主文件:触发条件、铁律、运行流程、数量目标
├── references/
│   ├── report-template.md   # 报告渲染模板
│   ├── schemas/             # 4 个 JSON schema:domain-plan / worker-result / report / audit
│   └── workers/             # 六板块 worker 任务书(01-papers ~ 06-industry)
└── scripts/                 # 聚合、核验、回填、渲染四个 Python 脚本
docs/
├── DESIGN.md                # v1 冻结设计书
├── INTRO.md                 # 设计介绍:背景、执行链路、字段表
└── USAGE.md                 # 使用说明与常见问题
source-maps/                 # 交付物样例:具身智能域三件套(报告 + json + audit)
```

## 安装

**方式一(推荐):让 Agent 直接装。** 在 Claude Code、Codex 等支持 agent skill 安装的工具里,直接说:

> 帮我安装这个 skill:https://github.com/JingLu7/domain-scout-skill

**方式二:手动。** 把本仓库 `skill/domain-scout/` 整个目录复制进你的 Agent 的 skills 目录即可,无额外依赖(脚本只用 Python 标准库)。

## 怎么用

1. 把 `skill/domain-scout/` 整个目录放进你的 Agent 的 skills 目录(任意支持 skill + subagent 的 Agent);
2. 对 Agent 说一个领域名,例如"帮我做具身智能领域的信息源地图"或"这个领域该关注谁";
3. Agent 触发 skill,依次执行:歧义门禁 -> 领域拆解 -> 六个并行 worker -> 聚合&验证 -> 渲染交付;
4. 拿到三份文件:`<domain>.md`(完整报告)、`<domain>.json`(唯一事实来源)、`<domain>.audit.json`(决策日志)。

详细步骤、输入输出、运行环境与常见问题见 [docs/USAGE.md](docs/USAGE.md)。

## 样例输出

具身智能域验收报告:[source-maps/embodied-ai.md](source-maps/embodied-ai.md)(528 行,六板块)。链接自检 134 条:PASS 125 / WARN 9 / FAIL 0;论文元数据核验 28 项,异常 0 项。

## 设计文档

- [docs/DESIGN.md](docs/DESIGN.md) — v1 冻结设计书:定位、报告骨架、数量目标、三层评测边界、未决项
- [docs/INTRO.md](docs/INTRO.md) — 执行链路逐节说明:歧义门禁、领域拆解、六 worker、聚合&验证、交付

## 状态

v1 最小闭环(2026-11-02):聚合/自检/渲染脚本 + 具身智能验收域三件套。已知遗留:worker 写纪律铁律与 canonical-title 规则尚未落进 SKILL.md/brief;3-run 结构性 QA 未启动;聚合脚本第 0 章存在硬编码。