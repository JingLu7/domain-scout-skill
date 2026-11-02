# 具身智能/机器人｜领域信息源地图

> 由 domain-scout 生成 · run_id: `20261030-110347-embodied` · 生成时间: 2026-11-02T06:57:45Z  
> 报告正文中文,官方名称与链接保留原文 · 学术/产业权重: 0.5/0.5  
> 状态词三分:未找到/未验证/不适用;403/429/登录墙/超时 ≠ 资源不存在(标 WARN)。

## 0. 领域概览

**定义**:具身智能/机器人 的软硬件一体机器人与具身学习领域。

**细分方向**:机器人操作(Manipulation)、导航与运动(Navigation & Locomotion)、模仿学习与 VLA 模型、仿真与 Sim2Real、多模态感知与规划、人形机器人(Humanoid)

**边界**:

- 纳入:软硬件一体的机器人系统、具身学习的软硬件栈
- 排除:纯 CV/NLP 无具身载体、纯机械结构设计(无学习)、纯消费数码

**检索策略**:中英双路检索;结构化 API 优先(OpenAlex/Crossref/GitHub API)+ 门户直抓;web_search 不可用(缺 key)时退化为 curl 直连,已记入 audit anomalies。时间窗:板块 3/4 近期近 3 个月、板块 6 动态近 6 个月,经典/历史高价值豁免但逐条标注。

**门禁记录**:明确领域直跑(gate=clear),无实质歧义。

**已知局限**:

- 本环境 web_search/web_fetch 缺 key,检索退化为 curl 直连,中文路覆盖受限
- HuggingFace 被环境阻断,HF 托管的数据集/权重/许可无法直验,已逐条标注
- Semantic Scholar 限速,部分论文元数据以 OpenAlex/Crossref 为准


## 1. 学术论文平台与关键论文

> 目标:平台 2~4 个;关键论文**板块合计** 3~5 篇(板块级总量,经典论文不受时间窗限制但须标注)。

### 1.1 arXiv (cs.RO — Robotics)(`平台`)
- **① 源**:arXiv (cs.RO — Robotics) — [arxiv.org/list/cs.RO/recent](https://arxiv.org/list/cs.RO/recent)
- **② 介绍**:预印本平台机器人分类 cs.RO,覆盖操作、导航、VLA、Sim2Real、人形全部细分方向;每日更新,时效性最强(多数 SOTA 论文首发于 arXiv)。检索与订阅入口均为可重复检索/可订阅形式。
- **③ 代表性内容**:
  - **HiFOR: Hierarchical Foresight with Action-Guided World Grounding for Vision-Language-Action Model** · Rongxing Ding, Hongyu Qu, Kehong Wu, Xudong Wang, Fan Zhang, Xinguang Xiang · (2026) · 2026-10-29 — cs.RO 近期提交样例(arXiv API 实测),体现 VLA+世界模型方向活跃度 [arxiv.org/abs/2610.40373](https://arxiv.org/abs/2610.40373)
  - **WorldBridge: Bridging Video and Action for Task Generalization in World Action Models** · Jun Cen, Yubo Guo, Hao Li, Liangkai Li, Yaoxu Lyu, Meng Wei · (2026) · 2026-10-29 — cs.RO 近期提交样例(World Action Models 方向) [arxiv.org/abs/2610.40748](https://arxiv.org/abs/2610.40748)
- **④ 推荐理由**:具身智能领域时效性第一入口:板块内所有经典论文(RT-2/OpenVLA/π₀ arXiv 版)首发或同步于此;cs.RO 是机器人系统论文(软硬件一体)最集中的分类,与领域边界完全吻合。
- **⑤ 访问入口**:[rss.arxiv.org/rss/cs.RO](https://rss.arxiv.org/rss/cs.RO) · 追踪:RSS feed(官方,实测 200):https://rss.arxiv.org/rss/cs.RO ;或 arXiv 站内检索式 https://arxiv.org/search/?searchtype=all&query=%22vision-language-action%22&start=0(类型:可直接订阅)

### 1.2 Robotics: Science and Systems (RSS) — proceedings(`平台`)
- **① 源**:Robotics: Science and Systems (RSS) — proceedings — [roboticsproceedings.org/](https://roboticsproceedings.org/)
- **② 介绍**:机器人系统领域旗舰会议,在线论文集 roboticsproceedings.org(实测标题 'Robotics: Science and Systems - Online Proceedings');覆盖操作、模仿学习、VLA 部署、移动操作与人形系统。RSS 2023/2024/2025 三届是近年关键论文的主要发表地(本板块 ACT/DROID/π₀ 三篇均收录于此,DOI 实测)。
- **③ 代表性内容**:
  - **Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware** · Tony Z. Zhao, Vikas Kumar, Sergey Levine, Chelsea Finn · (2023) · **经典/历史高价值** — RSS 论文集代表作,见板块级论文条目 [doi.org/10.15607/rss.2023.xix.016](https://doi.org/10.15607/rss.2023.xix.016)
  - **π₀: A Vision-Language-Action Flow Model for General Robot Control** · Kevin Black, Noah Brown, Danny Driess, Adnan Esmail, Michael Equi, Chelsea Finn · (2025) — RSS 论文集代表作,见板块级论文条目 [doi.org/10.15607/rss.2025.xxi.010](https://doi.org/10.15607/rss.2025.xxi.010)
- **④ 推荐理由**:具身智能领域系统论文(软硬件一体)最重要的正式发表渠道之一,与『纳入软硬件一体、排除纯算法』的领域边界高度匹配;论文集全免费开放,可逐届复查。
- **⑤ 访问入口**:[roboticsproceedings.org/](https://roboticsproceedings.org/) · 追踪:每年 6 月查看新增会议卷(如 RSS 2025 卷号 xxi);或在 OpenAlex 按 venue 复查:https://api.openalex.org/works?filter=primary_location.source.display_name.search:Robotics%20%3A%20Science%20and%20Systems (重搜型)(类型:可重复检索)

### 1.3 IEEE Robotics and Automation Letters (RA-L)(`平台`)
- **① 源**:IEEE Robotics and Automation Letters (RA-L) — [openalex.org/sources/S4210169774](https://openalex.org/sources/S4210169774)
- **② 介绍**:IEEE RA-L 是机器人领域短篇幅快速发表期刊,ISSN 2377-3774(OpenAlex 源记录实测),覆盖操作/导航/人形/感知方向。实测样例 EMOTION(2025, IEEE Robotics and Automation Letters)出自本期刊。IEEE Xplore 对 RSS/落地页有反爬(403/418,实测),建议以 OpenAlex 源页+重查式为主入口。
- **③ 代表性内容**:
  - **EMOTION: Expressive Motion Sequence Generation for Humanoid Robots With In-Context Learning** · (2025) · 2025-06-02 — OpenAlex 实测样例(人形+in-context 运动生成,近 6 个月窗口内高频被引) [openalex.org/W4410949625](https://openalex.org/W4410949625)
- **④ 推荐理由**:RA-L 是具身智能领域发文量大、覆盖面广的正式期刊渠道,人形机器人/操作方向论文高频发表于此(实测样例:EMOTION 2025);OpenAlex 源页完整可免 key 检索。
- **⑤ 访问入口**:[api.openalex.org/works?filter=primary_location.source.id:openalex.org/sources/S4210169774&sort=publication_date:desc&per-page=25](https://api.openalex.org/works?filter=primary_location.source.id:https://openalex.org/sources/S4210169774&sort=publication_date:desc&per-page=25) · 追踪:OpenAlex 按源 ISSN 2377-3774 重查;IEEE Xplore RSS (https://ieeexplore.ieee.org/rss?issn=2377-3774) 实测 418/302 被反爬拦截,不作为主入口(类型:可重复检索)

### 1.4 Conference on Robot Learning (CoRL) — PMLR volumes(`平台`)
- **① 源**:Conference on Robot Learning (CoRL) — PMLR volumes — [proceedings.mlr.press/v270/](https://proceedings.mlr.press/v270/)
- **② 介绍**:CoRL 是机器人学习领域旗舰学术会议(操作/模仿学习/VLA 方向核心会议),论文集由 PMLR(Proceedings of Machine Learning Research)发布,每年 11 月一届。已实测卷:第 8 届 CoRL,Munich, 2024-11-06~09,PMLR v270,2025-01-12 发布,264 篇论文(页面实测);编辑 Pulkit Agrawal / Oliver Kroemer / Wolfram Burgard(页面实测)。PMLR 首页可持续追踪新卷。
- **③ 代表性内容**:
  - **Equivariant Diffusion Policy** · Dian Wang, Stephen Hart, David Surovik, Tarik Kelestemu, (等) · (2024) — CoRL 2024 论文集样例(diffusion policy 方向,高引) [proceedings.mlr.press/v270/wang25a.html](https://proceedings.mlr.press/v270/wang25a.html)
  - **RT-Sketch: Goal-Conditioned Imitation Learning from Hand-Drawn Sketches** · Priya Sundaresan, Quan Vuong, Jiayuan Gu, Peng Xu, (等) · (2024) — CoRL 2024 论文集样例(模仿学习/低成本硬件) [proceedings.mlr.press/v270/sundaresan25a.html](https://proceedings.mlr.press/v270/sundaresan25a.html)
- **④ 推荐理由**:CoRL 是 VLA/模仿学习方向论文首发率最高的会议,本板块多篇关键论文(π₀、OpenVLA 扩展)的扩展版/相关 work 均发表于此;PMLR 全免费,论文集可逐年追踪。
- **⑤ 访问入口**:[proceedings.mlr.press/](https://proceedings.mlr.press/) · 追踪:PMLR 首页按年份/卷号检索 CoRL 卷(2024=v270, 2025 起 v297+);每届 CoRL 新增卷在会后 3-6 个月发布(类型:可重复检索)

### 1.5 RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control(`论文`)
- **① 源**:RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control — [arxiv.org/abs/2307.15818](https://arxiv.org/abs/2307.15818)
- **② 介绍**:2023 年 Google DeepMind 发表的 RT-2 论文:首次将网络规模预训练 VLM(PaLM-E/Gemini 骨干)扩展到机器人控制,证明 web 知识可迁移到通用机器人操作。是 VLA 范式的奠基/开山之作,被引 276 次(OpenAlex 实测)。
- **③ 代表性内容**:
  - **RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control** · Brohan, Anthony, Brown, Noah, Carbajal, Justice, Chebotar, Yevgen, Chen, Xi, Choromański, Krzysztof, Ding, Tianli, Driess, Danny, Dubey, Avinava, Finn, Chelsea, Florence, Pete, Fu, Chuyuan, Gonzalez Arenas, Montse, Gopalakrishnan, Keerthana, Han, Kehang, (共 54 位) · (2023) · **经典/历史高价值** — VLA 范式开山之作 [doi.org/10.48550/arxiv.2307.15818](https://doi.org/10.48550/arxiv.2307.15818)
- **④ 推荐理由**:VLA 范式开山之作:首次将 web 规模预训练知识迁移到机器人操作,是理解当今 RT/OpenVLA/π₀ 系列工作的起点;经典论文,豁免时间窗。
- **⑤ 访问入口**:[arxiv.org/abs/2307.15818](https://arxiv.org/abs/2307.15818) · 追踪:经典论文,无需持续追踪;后续工作可追踪 arXiv cs.RO RSS(见平台条目)(类型:人工查看)

### 1.6 Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (ACT)(`论文`)
- **① 源**:Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (ACT) — [doi.org/10.15607/rss.2023.xix.016](https://doi.org/10.15607/rss.2023.xix.016)
- **② 介绍**:2023 年 RSS 论文:提出 Action Chunking Transformers (ACT),用低成本硬件(非高算力 GPU)+ 少量示范即可学会精细双臂操作,是低算力 VLA/模仿学习路线的奠基工作,被引 674 次(OpenAlex 实测)。
- **③ 代表性内容**:
  - **Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware** · Tony Z. Zhao, Vikas Kumar, Sergey Levine, Chelsea Finn · (2023) · **经典/历史高价值** — 低算力 VLA/模仿学习奠基之作 [doi.org/10.15607/rss.2023.xix.016](https://doi.org/10.15607/rss.2023.xix.016)
- **④ 推荐理由**:高被引基准(674 引,OpenAlex 实测)且是低算力/低成本硬件路线的奠基论文,与领域『软硬件一体』边界高度匹配;经典,豁免时间窗。
- **⑤ 访问入口**:[doi.org/10.15607/rss.2023.xix.016](https://doi.org/10.15607/rss.2023.xix.016) · 追踪:经典论文;后续工作可追踪 RSS proceedings 或 arXiv RSS(类型:人工查看)

### 1.7 DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset(`论文`)
- **① 源**:DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset — [doi.org/10.15607/rss.2024.xx.120](https://doi.org/10.15607/rss.2024.xx.120)
- **② 介绍**:2024 年 RSS 论文(RSS 2024, DOI 实测):发布 DROID 大规模 in-the-wild 机器人操作数据集(多机器人、野外场景采集),被引 159 次(OpenAlex 实测),第一作者 Alexander Khazatsky(OpenAlex 实测)。数据规模细节不凭记忆陈述,以论文原文为准。
- **③ 代表性内容**:
  - **DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset** · Alexander Khazatsky, Karl Pertsch, Suraj Nair, Ashwin Balakrishna, Sudeep Dasari, Siddharth Karamcheti, Soroush Nasiriany, Mohan Kumar Srirama, Lawrence R. Chen, Kirsty Ellis, Peter David Fagan, Joey Hejna, (共 98 位) · (2024) · 2024-07-15 — 大规模 in-the-wild 操作数据集奠基之作;日期如实标注 2024-07-15 [doi.org/10.15607/rss.2024.xx.120](https://doi.org/10.15607/rss.2024.xx.120)
- **④ 推荐理由**:大规模 in-the-wild 操作数据集的奠基工作,是 VLA 训练数据的关键来源;98 位作者体现跨机构协作,是领域数据基础设施级贡献(2024-07-15 发布,日期已如实标注,按 §7 保留)。
- **⑤ 访问入口**:[doi.org/10.15607/rss.2024.xx.120](https://doi.org/10.15607/rss.2024.xx.120) · 追踪:经典论文;数据集持续更新可追踪 droid-dataset.github.io 或 RSS proceedings(类型:人工查看)

### 1.8 OpenVLA: An Open-Source Vision-Language-Action Model(`论文`)
- **① 源**:OpenVLA: An Open-Source Vision-Language-Action Model — [arxiv.org/abs/2406.09246](https://arxiv.org/abs/2406.09246)
- **② 介绍**:2024 年 arXiv 论文(Stanford/Stanford/UT Austin 等):开源 7B 参数 OpenVLA 模型,开放权重+开放训练代码,是 VLA 模型民主化的关键里程碑,被引 62 次(OpenAlex 实测,持续增长)。
- **③ 代表性内容**:
  - **OpenVLA: An Open-Source Vision-Language-Action Model** · Moo Jin Kim, Karl Pertsch, Siddharth Karamcheti, Ted G. Xiao, Ashwin Balakrishna, Suraj Nair, Rafael Rafailov, Ethan Foster, Lam, Grace, Pannag Sanketi, Quan Vuong, Thomas Kollar, (共 18 位) · (2024) · 2024-06-13 — VLA 民主化关键里程碑(开放权重+开放代码);日期如实标注 2024-06-13 [doi.org/10.48550/arxiv.2406.09246](https://doi.org/10.48550/arxiv.2406.09246)
- **④ 推荐理由**:VLA 模型民主化关键里程碑:开放权重+开放训练代码,是研究者可复现/可微调的 VLA 基线(2024-06-13 发布,日期已如实标注,超 6 个月窗口按 §7 标注保留)。
- **⑤ 访问入口**:[arxiv.org/abs/2406.09246](https://arxiv.org/abs/2406.09246) · 追踪:经典论文;后续工作可追踪 arXiv cs.RO RSS(类型:人工查看)

### 1.9 π₀: A Vision-Language-Action Flow Model for General Robot Control(`论文`)
- **① 源**:π₀: A Vision-Language-Action Flow Model for General Robot Control — [doi.org/10.15607/rss.2025.xxi.010](https://doi.org/10.15607/rss.2025.xxi.010)
- **② 介绍**:2024 年 arXiv(2024-10-31)/ 2025 年 RSS(2025-06-21)论文(Physical Intelligence):发布 π₀ 流模型 VLA,是 VLA 模型从 web 知识扩展到机器人控制的关键进展,被引 295 次(OpenAlex RSS 版) / 13 次(arXiv 版 W4404350116)。
- **③ 代表性内容**:
  - **π₀: A Vision-Language-Action Flow Model for General Robot Control** · Kevin Black, Noah Brown, Danny Driess, Adnan Esmail, Michael Equi, Chelsea Finn, Niccolo Fusai, Lachy Groom, Karol Hausman, Brian Ichter, Szymon Jakubczak, Tim Jones, (共 25 位) · (2025) · 2025-06-21 — VLA flow model 方向关键进展(RSS 2025, 295 引);日期如实标注 RSS 2025-06-21 / arXiv 2024-10-31 [doi.org/10.15607/rss.2025.xxi.010](https://doi.org/10.15607/rss.2025.xxi.010)
- **④ 推荐理由**:VLA flow model 方向关键进展:RSS 2025 收录,295 引(OpenAlex 实测),代表 2025 年 VLA 方向最新 SOTA 之一(超出 6 个月窗口,按 §7 日期如实标注保留)。
- **⑤ 访问入口**:[doi.org/10.15607/rss.2025.xxi.010](https://doi.org/10.15607/rss.2025.xxi.010) · 追踪:经典/高引论文;后续工作可追踪 RSS proceedings 或 arXiv RSS(类型:人工查看)

## 2. 数据集与基准平台

> 目标:平台 2~4 个;重要数据集**板块合计** 3~5 个(含获取方式与许可限制)。

### 2.1 Open X-Embodiment (OXE) — Google DeepMind 官方托管仓库(`平台`)
- **① 源**:Open X-Embodiment (OXE) — Google DeepMind 官方托管仓库 — [github.com/google-deepmind/open_x_embodiment](https://github.com/google-deepmind/open_x_embodiment)
- **② 介绍**:OXE 数据集与 RT-X 模型的官方发布/托管平台(GitHub)。聚合 21 个机构、22 种机器人 embodiment 的操作学习数据,统一标准数据格式,是具身操作方向事实上的数据枢纽。仓库含数据集索引、TFDS 加载指引、GCS 分发说明、RT-X 代码与 checkpoint,持续随 RT-X 系列维护。
- **③ 代表性内容**:
  - **Open X-Embodiment: Robotic Learning Datasets and RT-X Models** · (2023) · **经典/历史高价值** · 2023-10-13 — 22 种机器人、21 机构协作的跨 embodiment 操作数据集,527 个技能 / 160,266 个任务;任务类型:语言条件操作(抓取/放置/双臂等),经典基准。 [arxiv.org/abs/2310.08864](https://arxiv.org/abs/2310.08864)
- **④ 推荐理由**:具身智能操作方向数据基础设施级平台:跨机构最大规模标准化机器人数据集的官方出口,RT-X 通用策略的研究基础,长期追踪具身数据进展的首选入口。
- **⑤ 访问入口**:[github.com/google-deepmind/open_x_embodiment](https://github.com/google-deepmind/open_x_embodiment) · 追踪:GitHub Watch/Release 跟踪;数据更新经 GCS gs://gdm-robotics-open-x-embodiment 与 TFDS 同步;关联 arXiv:2310.08864(类型:可关注)

### 2.2 RoboCasa (含 RoboCasa365)(`平台`)
- **① 源**:RoboCasa (含 RoboCasa365) — [robocasa.ai/](https://robocasa.ai/)
- **② 介绍**:大规模机器人仿真基准平台,聚焦厨房日常场景的通用能力训练与评测:RoboCasa365 含 365 个日常任务、2,500+ 厨房场景、600+ 小时人类演示 + 1,600+ 小时合成演示,支持多任务学习、基础模型训练与终身学习设定,提供 Diffusion Policy / π0 / GR00T 等策略的基准化。官网 Updates 更新频繁(最新 2026-10-28 开放 agentic 提交),附 RoboCasa365 排行榜。
- **③ 代表性内容**:
  - **RoboCasa365** · 2026-02-18 — 具身基准:365 个日常厨房任务 × 2,500+ 多样化场景,2,200+ 小时机器人演示数据(v1.0 发布标注),附 300 个复合任务的逐帧子任务标注管线;任务类型:长程复合操作(pick/place/navigate)。 [robocasa.ai/](https://robocasa.ai/)
  - **RoboCasa: Large-Scale Simulation of Everyday Tasks for Generalist Robots** · (2024) · 2024-06-04 — 平台主论文:LLM/生成式 3D 工具构建拟人厨房环境 + 自动化轨迹生成扩展训练数据的仿真框架。 [arxiv.org/abs/2406.02523](https://arxiv.org/abs/2406.02523)
- **④ 推荐理由**:具身仿真与 Sim2Real 方向目前更新最活跃的大规模基准:场景/任务/标注三者齐备,且维持社区排行榜,适合持续追踪通用策略在各实验室外的可复现进展。
- **⑤ 访问入口**:[robocasa.ai/](https://robocasa.ai/) · 追踪:官网 Updates 时间线(按月更新)+ RoboCasa365 Leaderboard 页;论文 arXiv:2406.02523(类型:人工查看)

### 2.3 ManiSkill 3(`平台`)
- **① 源**:ManiSkill 3 — [maniskill.readthedocs.io/](https://maniskill.readthedocs.io/)
- **② 介绍**:基于 SAPIEN 的开源 GPU 并行机器人仿真与训练框架,聚焦操作技能:4090 上可 30,000+ FPS 采集 RGBD+分割数据,支持异构并行环境、Real2Sim 评估与 Sim2Real 部署;内置 PPO/SAC/TD-MPC2、行为克隆、Diffusion Policy、Octo/RDT-1B/RT-X 等调好的 RL/IL/VLA 基线;场景数据源自 AI2-THOR 与 ReplicaCAD;覆盖人形、移动操作、单臂等多 embodiment,主论文 RSS 2025(官方文档标注)。
- **③ 代表性内容**:
  - **ManiSkill3: GPU Parallelized Robotics Simulation and Rendering for Generalizable Embodied AI** · (2024) · 2024-10-01 — ManiSkill3 论文:GPU 并行仿真/渲染面向可泛化具身 AI;任务类型:桌面操作、灵巧操作、人形/移动操作任务族。 [arxiv.org/abs/2410.00425](https://arxiv.org/abs/2410.00425)
- **④ 推荐理由**:具身仿真数据生产与策略评测的主力开源引擎之一(GPU 并行吞吐 + 现成 VLA 基线),论文/文档/社区(Discord)活跃,适合追踪 sim2real 工具链演进;原站 manischool.github.io 已 404,官方入口迁移至 readthedocs 文档。
- **⑤ 访问入口**:[maniskill.readthedocs.io/en/latest/](https://maniskill.readthedocs.io/en/latest/) · 追踪:官方文档 Changelog 页(版本节奏 3.0.x);GitHub 仓库 haosulab/ManiSkill 本环境抓取超时,未验证(类型:人工查看)

### 2.4 Open X-Embodiment (OXE) 数据集(`数据集`)
- **① 源**:Open X-Embodiment (OXE) 数据集 — [arxiv.org/abs/2310.08864](https://arxiv.org/abs/2310.08864)
- **② 介绍**:跨 embodiment 机器人操作学习数据集:22 种机器人、21 个机构协作采集,527 个技能、160,266 个任务;统一标准数据格式(ROS 兼容 TFDS 格式),附 RT-X 通用策略模型。覆盖语言条件操作、多机器人迁移等任务类型,是 X-robot policy 研究的基准底座。
- **③ 代表性内容**:
  - **Open X-Embodiment** · 2023-10-13 — 用途:跨 embodiment 通用操作策略预训练与正迁移研究;规模:22 机器人 / 527 技能 / 160,266 任务;任务类型:语言条件单臂/双臂/移动操作。获取:tfds.load(dataset_name) 或 gsutil 拉取 GCS gs://gdm-robotics-open-x-embodiment/{dataset_name};许可:代码 Apache-2.0、数据 CC-BY 4.0(仓库原文)。 [github.com/google-deepmind/open_x_embodiment](https://github.com/google-deepmind/open_x_embodiment)
- **④ 推荐理由**:具身操作数据的事实标准基准:规模与多机构多样性无可替代,RT-X 证明跨 embodiment 正迁移,后续 VLA/操作模型普遍以其为预训练底座,必须长期追踪。
- **⑤ 访问入口**:[arxiv.org/abs/2310.08864](https://arxiv.org/abs/2310.08864) · 追踪:arXiv:2310.08864 + OpenAlex doi:10.1109/icra57147.2024.10611477;数据入口官方 GitHub 仓库(类型:可重复检索)

### 2.5 DROID (Distributed Robot Interaction Dataset)(`数据集`)
- **① 源**:DROID (Distributed Robot Interaction Dataset) — [droid-dataset.github.io/](https://droid-dataset.github.io/)
- **② 介绍**:大规模野采(in-the-wild)机器人操作数据集:76k 演示轨迹 / 350 小时交互数据,13 个机构、50 名采集者、北美/亚洲/欧洲共 564 场景、86 任务,12 个月采集;统一 Franka Panda + Zed 2 双目 + 腕部相机 + Quest 2 遥操作硬件,1417 个相机视角含完整标定;附策略学习代码与硬件复现指南,并持续更新(2024-12 语言标注、2025-04 36k 集相机标定)。
- **③ 代表性内容**:
  - **DROID** · 2024-03-19 — 用途:训练/评测高鲁棒、可泛化的真实环境操作策略;规模:76k 轨迹 / 350h / 564 场景 / 86 任务;任务类型:真实世界桌面操作(多视角 RGBD)。获取:tfds.load("droid", data_dir="gs://gresearch/robotics") 或官方 Colab 快速上手;官方页声明 open source the full dataset(许可细则未在官方页标注,HF 镜像页本环境无法核验)。 [droid-dataset.github.io/](https://droid-dataset.github.io/)
- **④ 推荐理由**:与 OXE 互补的真实世界大规模基准:统一硬件 + 野采场景多样性最强之一,RSS 2024 发表,是 sim-free 操作泛化研究的标准训练集,需长期跟踪其标注/扩集更新。
- **⑤ 访问入口**:[droid-dataset.github.io/](https://droid-dataset.github.io/) · 追踪:官网 Updates 时间线(2024-12 / 2025-04 有数据更新);论文 arXiv:2403.12945(类型:人工查看)

### 2.6 AgiBot World(`数据集`)
- **① 源**:AgiBot World — [agibot-world.com/](https://agibot-world.com/)
- **② 介绍**:智元机器人发布的大规模真机操作数据集平台:100 万+ 轨迹、217 个任务、5 类部署场景,数据量较既有数据集提升一个数量级;标准化采集管线 + 人工在环校验,可扩展至灵巧手与视触传感器;配套 Genie Operator-1 (GO-1) 通用策略,论文称其在域内/域外平均比以 OXE 预训练的策略提升 30%;声明数据、工具与模型全部开源。
- **③ 代表性内容**:
  - **AgiBot World** · 2025-03-09 — 用途:规模化真机操作策略训练与 VLA 数据底座;规模:1M+ 轨迹 / 217 任务 / 5 场景;任务类型:真实环境日常操作(含灵巧手长程任务)。获取:官网 + 论文标注的开源渠道(HF/GitHub,本环境 HF 被阻断未直验);许可:论文声明开源,具体许可证条款本环境未能核验(官网为 JS SPA,curl 仅得标题文本,见 anomalies)。 [arxiv.org/abs/2503.06669](https://arxiv.org/abs/2503.06669)
- **④ 推荐理由**:2025 年以来真机数据规模最大的公开数据集之一,代表国内具身数据基础设施最高水平,且给出基于其的 GO-1 通用策略对比结果,对判断具身数据 scale-up 路线有直接参考价值。
- **⑤ 访问入口**:[agibot-world.com/](https://agibot-world.com/) · 追踪:官网(智元机器人 AgiBot);论文 arXiv:2503.06669 随 GO-1 迭代更新(类型:人工查看)

### 2.7 RH20T(`数据集`)
- **① 源**:RH20T — [rh20t.github.io/](https://rh20t.github.io/)
- **② 介绍**:上海交大发布的综合性真机多模态机器人数据集:110,000+ 次 contact-rich 操作序列,147 个任务(48 来自 RLBench、29 来自 MetaWorld、70 自提),覆盖多种技能/场景/机器人/相机视角;每条序列含视觉、力、音频、动作信息及对应人类演示视频与语言描述;RGB 约 5TB、RGBD 约 10TB;提供数据解析可视化 API(rh20t_api),ICRA 2024 发表,附逐任务 Google Drive/百度云下载链接。
- **③ 代表性内容**:
  - **RH20T: A Comprehensive Robotic Dataset for Learning Diverse Skills in One-Shot** · (2023) · 2023-07-02 — 用途:one-shot 模仿学习与多模态(视觉+力+语音)技能泛化;规模:110k+ 序列 / 147 任务 / RGB ~5TB;任务类型:真实世界 contact-rich 操作。获取:官网逐任务 Google Drive / 百度网盘直接下载(Rclone 推荐),无需申请;许可(官网原文):RH20T-C(scene_0001–0005)CC BY-SA 4.0,RH20T-NC(scene_0006–0010)CC BY-NC 4.0。 [arxiv.org/abs/2307.00595](https://arxiv.org/abs/2307.00595)
- **④ 推荐理由**:多模态(力/触觉/音频)真机数据的稀缺公开源,one-shot 技能学习方向的事实基准,许可条款分商用/非商用两档明确标注,值得作为多模态感知方向的持续数据源。
- **⑤ 访问入口**:[rh20t.github.io/](https://rh20t.github.io/) · 追踪:官网任务-下载链接表;论文 arXiv:2307.00595 (ICRA 2024)(类型:人工查看)

### 2.8 CALVIN (Composing Actions from Language and Vision)(`数据集`)
- **① 源**:CALVIN (Composing Actions from Language and Vision) — [github.com/mees/calvin](https://github.com/mees/calvin)
- **② 介绍**:开源仿真基准:语言条件、长程机器人操作策略学习。场景复杂度(序列长度/动作空间/语言)超越既有 vision-and-language 机器人任务数据集,支持灵活传感器配置;提供 A/B/C/D 四个子集(ABC 训练、D 零样本评测),零样本新指令/新环境/新物体评测协议;附多上下文模仿学习基线与一键数据集下载脚本;仓库 MIT 许可,~1,000 stars,长期维护(273 commits)。
- **③ 代表性内容**:
  - **CALVIN: A Benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks** · (2021) · **经典/历史高价值** · 2021-12-06 — 用途:语言条件长程操作策略基准(VLA 方向标准仿真评测);规模:4 个场景环境(A–D)子集,子集 D 用于零样本泛化,debug 子集 1.3GB 快速上手;任务类型:语言条件桌面操作。获取:仓库内 download_data.sh 直接下载(按 D/ABC/ABCD 子集选择);许可:代码与数据集 MIT(仓库标注)。 [arxiv.org/abs/2112.03227](https://arxiv.org/abs/2112.03227)
- **④ 推荐理由**:VLA/语言条件操作方向的经典仿真基准,引用面极广(几乎所有 VLA 工作都会报 CALVIN ABCD 泛化分数),虽为 2021 年发布仍是长期追踪的固定评测标尺,经典豁免时间窗。
- **⑤ 访问入口**:[github.com/mees/calvin](https://github.com/mees/calvin) · 追踪:GitHub Watch/Issues(作者 Oier Mees 持续维护);论文 arXiv:2112.03227(类型:可关注)

## 3. 领域重要人物

> 目标:3~5 位。**基础交付必须**:姓名/机构/方向/主页/关注入口;**增强可选**:仅高价值可核实近况才摘录动态。不强制每人有动态,不为凑数收录低价值动态。

### 3.1 Sergey Levine(`人物`)
- **① 源**:Sergey Levine — [cs.berkeley.edu/~svlevine/](http://cs.berkeley.edu/~svlevine/)
- **② 介绍**:University of California, Berkeley EECS 助理教授,RAIL(Robotics and AI Lab @ Berkeley)负责人。研究方向:决策与控制中的机器学习,重点是强化学习、逆强化学习与模仿学习的深度算法及其在自主机器人(操作/导航/运动)上的应用。
- **③ 代表性内容**:
  - **Trust Region Policy Optimization (TRPO)** · John Schulman, Sergey Levine, Philipp Moritz, Michael I. Jordan, Pieter Abbeel · (2015) · **经典/历史高价值** — 经典策略梯度算法,具身/机器人深度 RL 训练的基石之一(经典豁免)。 [arxiv.org/abs/1502.05477](https://arxiv.org/abs/1502.05477)
  - **Soft Actor-Critic: Off-Policy Maximum Entropy Deep Reinforcement Learning with a Stochastic Actor** · Tuomas Haarnoja, Aurick Zhou, Pieter Abbeel, Sergey Levine · (2018) · **经典/历史高价值** — 机器人连续控制最常用 RL 算法之一(经典豁免)。 [arxiv.org/abs/1801.01290](https://arxiv.org/abs/1801.01290)
  - **Behavioral Cloning Mystery** · Seohong Park, Sergey Levine · (2026) · 2026-10-05 — 近 3 个月新论文:行为克隆为何/如何失效的理论分析,与 VLA/模仿学习训练路线直接相关。 [arxiv.org/abs/2610.07056](https://arxiv.org/abs/2610.07056)
- **④ 推荐理由**:具身智能学术节点核心人物:RAIL 是机器人学习头部 lab,Levine 是高被引作者(OpenAlex:Berkeley 作者记录 cited_by_count 约 8.9 万,718 篇),长期输出机器人 RL/IL/VLA 代表性算法,是方向学术进展的稳定信号源。
- **⑤ 访问入口**:[cs.berkeley.edu/~svlevine/](http://cs.berkeley.edu/~svlevine/) · 追踪:主页 + Twitter/X @svlevine(主页直接跳转确认可达);新论文可重复检索 OpenAlex author.id:A5026322200 或 rll.berkeley.edu 出版物页。(类型:可关注)

### 3.2 Pieter Abbeel(`人物`)
- **① 源**:Pieter Abbeel — [www.cs.berkeley.edu/~pabbeel/](https://www.cs.berkeley.edu/~pabbeel/)
- **② 介绍**:University of California, Berkeley EECS 教授,Covariant 联合创始人/CEO(机器人基础模型创业公司)。研究方向:机器学习驱动的机器人自主控制(强化学习/模仿学习/元学习),代表工作 MAML、TRPO,学术与产业双节点。
- **③ 代表性内容**:
  - **Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks (MAML)** · Chelsea Finn, Pieter Abbeel, Sergey Levine · (2017) · **经典/历史高价值** — 少样本元学习奠基工作,具身少样本技能适应的方法论源头之一(经典豁免)。 [arxiv.org/abs/1703.03400](https://arxiv.org/abs/1703.03400)
  - **Trust Region Policy Optimization (TRPO)** · John Schulman, Sergey Levine, Philipp Moritz, Michael I. Jordan, Pieter Abbeel · (2015) · **经典/历史高价值** — 经典策略梯度算法,机器人/具身决策训练的基石之一(经典豁免)。 [arxiv.org/abs/1502.05477](https://arxiv.org/abs/1502.05477)
  - **Scaling Online Exploration for Robot Agents** · Runhan Huang, Xiangcheng Zhang, Haoyu Chen, ..., Pieter Abbeel, Yilun Du · (2026) · 2026-10-15 — 近 3 个月新论文:机器人在线探索的规模化方法(UC Berkeley/Stanford 合作)。 [arxiv.org/abs/2610.22496](https://arxiv.org/abs/2610.22496)
- **④ 推荐理由**:具身智能学术+产业双节点核心人物:RL/元学习经典作者,其创业公司 Covariant 是机器人基础模型代表性创业公司;跟踪他的主页/Covariant 发布可覆盖学术进展与产业落地两条线。
- **⑤ 访问入口**:[www.cs.berkeley.edu/~pabbeel/](https://www.cs.berkeley.edu/~pabbeel/) · 追踪:主页 News 栏 + Twitter/X @pabbeel(主页直接跳转确认);Covariant 官网 covariant.ai;新论文可重复检索 OpenAlex author.id:A5049349154。(类型:可关注)

### 3.3 Chelsea Finn(`人物`)
- **① 源**:Chelsea Finn — [profiles.stanford.edu/chelsea-finn](https://profiles.stanford.edu/chelsea-finn)
- **② 介绍**:Stanford University Computer Science / Electrical Engineering 助理教授。研究方向:少样本/连续强化学习、离线强化学习、模仿学习与机器人学习(少样本策略学习、机器人操作),具身智能学术节点。
- **③ 代表性内容**:
  - **Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks (MAML)** · Chelsea Finn, Pieter Abbeel, Sergey Levine · (2017) · **经典/历史高价值** — MAML 第一作者,少样本快速适应的核心方法(经典豁免)。 [arxiv.org/abs/1703.03400](https://arxiv.org/abs/1703.03400)
  - **Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (ALOHA)** · Tony Z. Zhao, Vikash Kumar, Sergey Levine, Chelsea Finn · (2023) · **经典/历史高价值** — ALOHA 低成本双臂遥操作论文(合著),开启低成本 bimanual 模仿学习数据路线(经典豁免)。 [arxiv.org/abs/2304.13705](https://arxiv.org/abs/2304.13705)
  - **Reinforcement Learning for Real-Time Vision-Language-Action Policies** · Perry Dong, Kuo-Han Hung, Dorsa Sadigh, Chelsea Finn · (2026) · 2026-09-16 — 近 3 个月新论文:VLA 策略的实时 RL 微调,推进 2026 年 VLA 在线学习路线。 [arxiv.org/abs/2609.18207](https://arxiv.org/abs/2609.18207)
- **④ 推荐理由**:具身智能学术节点核心人物:MAML(第一作者)与 ALOHA(合著)两大代表性工作的共同核心作者,少样本 RL/模仿学习/VLA 方向头部,其 Stanford 实验室持续输出机器人学习新方法;近 3 个月有高质量窗内论文。
- **⑤ 访问入口**:[profiles.stanford.edu/chelsea-finn](https://profiles.stanford.edu/chelsea-finn) · 追踪:Stanford Profiles Publications 标签 + Google Scholar(user=vfPE6hgAAAAJ,主页直接跳转确认);新论文可重复检索 OpenAlex author.id:A5005431772。个人主页 ai.stanford.edu/~cbfinn 本环境不可达,以 Stanford Profiles 为入口。(类型:可重复检索)

### 3.4 Kevin Zakka(`人物`)
- **① 源**:Kevin Zakka — [kzakka.com/](https://kzakka.com/)
- **② 介绍**:UC Berkeley RLL(Robot Learning Lab,导师 Pieter Abbeel)末年 PhD 学生,Google PhD Fellowship。研究方向:人形机器人全身控制、大规模仿真与 sim-to-real 迁移、系统辨识;MuJoCo 机器人学习生态(mjlab / mjviser / MuJoCo Playground)核心维护者,开源节点。
- **③ 代表性内容**:
  - **RoboPianist: Dexterous Piano Playing with Deep Reinforcement Learning** · Kevin Zakka, Philipp Wu, Laura Smith, Nimrod Gileadi, Taylor Howell, Xue Bin Peng, Sumeet Singh, Yuval Tassa, Pete Florence, Andy Zeng, Pieter Abbeel · (2023) · **经典/历史高价值** — 灵巧操作深度 RL 代表作(Google DeepMind 合作)(经典豁免)。 [arxiv.org/abs/2304.04150](https://arxiv.org/abs/2304.04150)
  - **mjlab: A Lightweight Framework for GPU-Accelerated Robot Learning(技术报告)** · Kevin Zakka, Qiayuan Liao, Brent Yi, Louis Le Lay, Koushil Sreenath, Pieter Abbeel · (2026) · 2026-01-29 — mjlab 技术报告;项目 2025-09 开源为 mujocolab 旗舰(GitHub 3316★),是 2025-2026 机器人学习仿真生态的核心基础设施。 [arxiv.org/abs/2601.22074](https://arxiv.org/abs/2601.22074)
  - **mjlab v1.6.0 release** · mujocolab (Kevin Zakka 主导) · (2026) · 2026-08-09 — 近 3 个月开源发布(GitHub API 核实:2026-08-09 v1.6.0,此前 2026-07-22 v1.5.3、07-17 v1.5.2、07-15 v1.5.1,高频迭代)。 [github.com/mujocolab/mjlab/releases/tag/v1.6.0](https://github.com/mujocolab/mjlab/releases/tag/v1.6.0)
  - **SuperMimic: Scaling Humanoid Whole-Body Control with One Differentiable World Model** · Qiayuan Liao, Yiyang Shao, Junfeng Long, Kevin Zakka, Roberto Horowitz, Pieter Abbeel, Koushil Sreenath · (2026) · 2026-10-20 — 近 3 个月新论文:人形全身控制的可微世界模型,与方向细分项「人形机器人」直接相关。 [arxiv.org/abs/2610.28480](https://arxiv.org/abs/2610.28480)
- **④ 推荐理由**:具身智能开源节点核心人物:MuJoCo 机器人学习仿真栈(mjlab/mjviser/MuJoCo Playground)核心作者,GitHub 贡献证据可查;其发布节奏是观察具身仿真/全身控制/sim2real 开源进展的关键信号源。
- **⑤ 访问入口**:[kzakka.com/](https://kzakka.com/) · 追踪:主页 News 栏 + Twitter/X @kevin_zakka(主页直接跳转确认);Repo Watch:github.com/mujocolab/mjlab(Release 流);新论文可重复检索 OpenAlex author.id:A5023707892。(类型:可关注)

### 3.5 Karol Hausman(`人物`)
- **① 源**:Karol Hausman — [karolhausman.github.io/](https://karolhausman.github.io/)
- **② 介绍**:Physical Intelligence(PI)联合创始人;此前 Google DeepMind Staff Research Scientist、Stanford 兼职教授。研究方向:机器人与多模态智能——机器人 Transformer(RT-1)、具身多模态大模型(PaLM-E、SayCan、Code as Policies)与 PI 的 VLA 基础模型(π 系列),产业前沿节点。
- **③ 代表性内容**:
  - **Code as Policies: Language Model Programs for Embodied Control** · Jacky Liang, Wenlong Huang, Fei Xia, Peng Xu, Karol Hausman, Brian Ichter, Pete Florence, Andy Zeng · (2023) · **经典/历史高价值** — 语言模型程序作为具身策略的代表工作,具身 LLM 路线早期奠基作之一(经典豁免)。 [arxiv.org/abs/2209.07753](https://arxiv.org/abs/2209.07753)
  - **$\pi_0$: A Vision-Language-Action Flow Model for General Robot Control** · Kevin Black, Noah Brown, Danny Driess, Adnan Esmail, Michael Equi, Chelsea Finn, Niccolo Fusai, Lachy Groom, Karol Hausman, ...(PI 团队 26 人) · (2024) · **经典/历史高价值** — PI 旗舰 VLA 基础模型,具身智能 2025 年后最活跃的模型路线之一(经典豁免)。 [arxiv.org/abs/2410.24164](https://arxiv.org/abs/2410.24164)
  - **Frontier Models for Every Robot: Announcing our API beta** · Physical Intelligence 团队 · (2026) · 2026-10-13 — 近 3 个月可核实动态:PI 宣布模型 API beta(数据上传/微调/云端推理),产业落地重要节点。 [pi.website/blog/api-beta](https://pi.website/blog/api-beta)
- **④ 推荐理由**:具身智能产业前沿节点核心人物:Google Robotics → RT-1/SayCan → PI 的连续主创,VLA/具身多模态模型路线的学术-产业桥梁;跟踪其个人主页与 PI 官网博客可覆盖该路线的模型发布与产业动态。
- **⑤ 访问入口**:[karolhausman.github.io/](https://karolhausman.github.io/) · 追踪:个人 GitHub Pages 主页(Research/News)+ Google Scholar(user=yy0UFOwAAAAJ,主页直接跳转确认)+ Twitter/X @hausman_k(主页直接跳转确认);PI 发布跟踪 https://pi.website/blog(API/模型更新)与 X @physical_int。(类型:可重复检索)

## 4. 行业资讯平台

> 目标:平台 2~4 个;每平台近期文章 1~2 条(近 3 个月,**新鲜度锚点:证明持续更新与报道质量,非热点综述**)。

### 4.1 RoboHub(`平台`)
- **① 源**:RoboHub — [robohub.org/](https://robohub.org/)
- **② 介绍**:英文机器人行业垂直媒体,定位「机器人行业新闻+学界访谈」:覆盖人形机器人、操作/抓取、机器人学习/模仿学习、导航与运动、工业应用全方向;更新频率每周数条新闻与深度文,另有固定每周栏目 Robot Talk(研究员/工程师访谈)。
- **③ 代表性内容**:
  - **Humanoid robots can sprint and box – but the real test is doing the laundry** · 2026-10-12 — 报道北京 World Humanoid Robot Games 2026:人形机器人百米 8.64 秒、拳击/足球,但文章指出真实价值考验在洗衣等家务操作任务——直接对应人形+操作方向。 [robohub.org/humanoid-robots-can-sprint-and-box-but-the-real-test-is-doing-the-laundry/](https://robohub.org/humanoid-robots-can-sprint-and-box-but-the-real-test-is-doing-the-laundry/)
  - **First 11 vs 11 humanoid soccer game played at RoboCup 2026** · 2026-08-28 — RoboCup 史上首个 11 人制人形机器人联赛赛报道,含 RoboCup 联盟主席对硬件+智能水平提升的评价——导航与运动/人形方向锚点。 [robohub.org/first-11-vs-11-humanoid-soccer-game-played-at-robocup-2026/](https://robohub.org/first-11-vs-11-humanoid-soccer-game-played-at-robocup-2026/)
- **④ 推荐理由**:英文机器人垂直媒体,垂直度高、学界-产业联动强,近期内容密集覆盖人形机器人、操作、机器人学习等具身智能核心方向,适合作为英文第一路长期追踪源。
- **⑤ 访问入口**:[robohub.org/feed/](https://robohub.org/feed/) · 追踪:官方 RSS feed(curl 实测 200,返回 RSS 2.0 XML,首条 pubDate 2026-10-30)。(类型:可直接订阅)

### 4.2 IEEE Spectrum: Robotics(`平台`)
- **① 源**:IEEE Spectrum: Robotics — [spectrum.ieee.org/topic/robotics](https://spectrum.ieee.org/topic/robotics)
- **② 介绍**:高质量综合科技媒体 IEEE Spectrum 的官方 Robotics 常设 topic 栏;内容与本域关联性:robotics 是其一级 topic,深度覆盖人形机器人、灵巧手/操作、机器人安全与 AI、导航等方向,兼有每周 Video Friday 短视频栏目;更新频率每周数条长文+每周视频。
- **③ 代表性内容**:
  - **The Robot I Didn’t Expect to Build** · 2026-10-19 — Agility Robotics 关于首个'实用型机器人工人' Digit 5 重新设计的一手叙述,直接对应人形/操作方向。 [spectrum.ieee.org/agility-robotics-digit-5-redesign](https://spectrum.ieee.org/agility-robotics-digit-5-redesign)
  - **This Disembodied Hand Is All the Robot You Need** · 2026-10-08 — 多用途关节的'行走机械手'设计报道,讨论多功能部件对更灵活机器人设计的意义——操作方向技术报道。 [spectrum.ieee.org/walking-robotic-hand](https://spectrum.ieee.org/walking-robotic-hand)
- **④ 推荐理由**:权威综合科技媒体的官方机器人 topic 栏(补充位),长文质量与技术评估视角与纯垂直媒体互补,对具身智能产业链(大厂/头部创业公司)报道持续。
- **⑤ 访问入口**:[spectrum.ieee.org/feeds/topic/robotics.rss](https://spectrum.ieee.org/feeds/topic/robotics.rss) · 追踪:官方 topic 栏 RSS(取自 topic 页 <link rel=alternate>;curl 实测 200 且返回 279KB 的 RSS 2.0 XML,首条 pubDate 2026-10-30)。(类型:可直接订阅)

### 4.3 机器人大讲堂 (Leaderobot)(`平台`)
- **① 源**:机器人大讲堂 (Leaderobot) — [www.leaderobot.com/](https://www.leaderobot.com/)
- **② 介绍**:中文机器人产业垂直媒体(官网 title 自署「机器人大讲堂,立德机器人平台」);覆盖人形机器人、具身智能、机器人融资、灵巧手/传感器供应链、工业落地等方向;更新频率每日多篇,融资与落地快报密度高。
- **③ 代表性内容**:
  - **谁在为人形机器人造“神经末梢”?** · 2026-10-21 — 人形机器人感知/执行「神经末梢」式部件供应链报道(ADI 芯片如何嵌入机器人),对应具身智能产业链/操作方向。 [www.leaderobot.com/news/10344](https://www.leaderobot.com/news/10344)
  - **马拉松“破2”的萨维,在20米跑道上输给了一台机器人** · 2026-10-21 — 机器人 20 米短跑击败马拉松「破2」名将的事件报道,展示导航与运动/人形方向的能力边界。 [www.leaderobot.com/news/10343](https://www.leaderobot.com/news/10343)
- **④ 推荐理由**:中文垂直源一等公民:官网栏目页可直连(替代无法直连的公众号),对中国人形机器人/具身智能产业(融资、应用、供应链)更新密集,是中文第一路的主要垂直资讯源。
- **⑤ 访问入口**:[www.leaderobot.com/news](https://www.leaderobot.com/news) · 追踪:无官方 RSS / Newsletter(/feed、/rss、/rss.xml、/atom.xml 均实测 404);人工查看新闻栏目页 https://www.leaderobot.com/news(实测 200,列表含当日最新条目)。(类型:人工查看)

### 4.4 量子位 QbitAI(机器人 tag 页)(`平台`)
- **① 源**:量子位 QbitAI(机器人 tag 页) — [www.qbitai.com/tag/机器人](https://www.qbitai.com/tag/机器人)
- **② 介绍**:中文头部 AI/科技媒体量子位的机器人 tag 栏目页(官网为微信公众号矩阵镜像,公众号不可直连,用官网栏目页替代并标注);覆盖具身智能、人形机器人、VLA/机器人学习、机器人融资与行业事件,更新频率高(每月数十条机器人相关文章)。
- **③ 代表性内容**:
  - **“AlphaGo”杀进足球场!自我对弈140年,机器人成“梅西终结者”** · 2026-09-25 — 强化学习/自我对弈训练的人形足球机器人报道(导航与运动+学习方向)。 [www.qbitai.com/2026/09/497278.html](https://www.qbitai.com/2026/09/497278.html)
  - **稚晖君把机器人卖到2万元一台,可人可狗可开发!** · 2026-09-23 — 稚晖君开源机器人「可人可狗可开发」消费/开发向报道,反映人形/四足硬件向开发者市场扩散(产业+人形方向)。 [www.qbitai.com/2026/09/496304.html](https://www.qbitai.com/2026/09/496304.html)
- **④ 推荐理由**:中文具身智能报道密度最高的头部科技媒体之一,tag 页可直连且文章日期标注规范;作为中文综合媒体视角补充,与 Leaderobot 的垂直产业视角互补。
- **⑤ 访问入口**:[www.qbitai.com/feed](https://www.qbitai.com/feed) · 追踪:官网 RSS(curl 实测 200 且返回 RSS 2.0 XML);注意:为全站 feed(含非机器人内容),无机器人栏目独立 RSS,订阅后需按关键词过滤。(类型:可直接订阅)

## 5. 开源项目与技术社区

> 目标:组织/代码空间 1~3 个;代表项目 3~5 个(不限 GitHub;star/最近推送/维护者均有 API 证据)。

### 5.1 Physical-Intelligence (GitHub Organization)(`组织`)
- **① 源**:Physical-Intelligence (GitHub Organization) — [github.com/Physical-Intelligence](https://github.com/Physical-Intelligence)
- **② 介绍**:工业界具身智能实验室(Physical Intelligence,π 系列 VLA 模型团队)官方代码空间;定位:工业。主要仓库:openpi(π0/π0.5 开源实现)、及其训练/微调配套;组织近期活跃(旗舰仓库 2026-08 有推送)。
- **③ 代表性内容**:
  - **openpi — π0/π0.5 开源 VLA 实现与训练管线** — 开放 π0/π0.5 VLA 模型权重与训练/微调管线,开源 VLA 的事实参考实现;14,491⭐,最近推送 2026-08-24(Apache-2.0);维护者证据:/repos/Physical-Intelligence/openpi/contributors?per_page=5 → kvablack 46 / uzhilinsky 27 / kpertsch 21 / jimmyt857 20 commits [github.com/Physical-Intelligence/openpi](https://github.com/Physical-Intelligence/openpi)
- **④ 推荐理由**:头部实验室 org:其 openpi 是模仿学习/VLA 细分方向被论文与社区高频复用的开放基线,完全落在「机器人学习可直接使用或常被复用」的领域边界内。
- **⑤ 访问入口**:[github.com/Physical-Intelligence](https://github.com/Physical-Intelligence) · 追踪:GitHub 组织页关注(Watch the org)+ 关键仓库 Release 路径 /Physical-Intelligence/openpi/releases(类型:可关注)

### 5.2 NVIDIA (GitHub Organization,机器人/具身相关仓库)(`组织`)
- **① 源**:NVIDIA (GitHub Organization,机器人/具身相关仓库) — [github.com/NVIDIA](https://github.com/NVIDIA)
- **② 介绍**:工业(英伟达)官方代码空间,具身智能相关仓库:Isaac-GR00T(通用机器人基础模型 N1.x)、cosmos-framework、IsaacCapture、warp 等;org 仓库列表 API 200 实测(100 仓快照),Isaac-GR00T 近期持续更新。
- **③ 代表性内容**:
  - **Isaac-GR00T — NVIDIA 通用机器人基础模型** — GR00T N1.7 开放权重+工具链,面向人形/双臂的具身基础模型;8,298⭐,最近推送 2026-10-29(Apache-2.0);维护者证据:/contributors?per_page=5 → youliangtan 33 / ryhalabi 24 / HuFY-dev 16 commits [github.com/NVIDIA/Isaac-GR00T](https://github.com/NVIDIA/Isaac-GR00T)
  - **cosmos-framework — NVIDIA 世界模型框架(机器人感知/仿真相关)** — 世界模型推理框架,用于具身场景的感知与 Sim2Real 数据侧;591⭐,最近推送 2026-10-31(org 仓库列表 API 实测) [github.com/NVIDIA/cosmos-framework](https://github.com/NVIDIA/cosmos-framework)
- **④ 推荐理由**:工业侧具身开放生态枢纽:人形机器人 + 基础模型权重开放,覆盖本域 6 个细分方向中至少 4 个(人形、操作、基础模型、仿真正交)。
- **⑤ 访问入口**:[github.com/NVIDIA](https://github.com/NVIDIA) · 追踪:org 页 Watch + 机器人相关仓库 Release 路径 /NVIDIA/Isaac-GR00T/releases(建议只 watch 该仓库而非整个 org)(类型:可关注)

### 5.3 ARISE Initiative (GitHub Organization)(`组织`)
- **① 源**:ARISE Initiative (GitHub Organization) — [github.com/ARISE-Initiative](https://github.com/ARISE-Initiative)
- **② 介绍**:学术社区组织(UC Berkeley 牵头的机器人操作研究联盟)官方代码空间;定位:学术/社区。主要仓库:robosuite(操作仿真框架与基准,旗舰)、RoboCasa 等相关仓;robosuite 2026-07 仍有推送。
- **③ 代表性内容**:
  - **robosuite — 模块化机器人操作仿真框架与 benchmark** — 机器人学习(操作/仿真 Sim2Real)最常用的开源仿真底座之一;2,691⭐,最近推送 2026-07-11;许可为自定义(GitHub 标注 NOASSERTION);维护者证据:/contributors?per_page=5 → kevin-thankyou-lin 376 / snasiriany 227 / zhuyifengzju 133 commits [github.com/ARISE-Initiative/robosuite](https://github.com/ARISE-Initiative/robosuite)
- **④ 推荐理由**:仿真 Sim2Real + 操作细分方向的学术枢纽:大量机器人学习实验以 robosuite 为环境底座,符合「常被复用」标准。
- **⑤ 访问入口**:[github.com/ARISE-Initiative](https://github.com/ARISE-Initiative) · 追踪:org 页 Watch + 仓库 Release 路径 /ARISE-Initiative/robosuite/releases(类型:可关注)

### 5.4 LeRobot (huggingface/lerobot)(`项目`)
- **① 源**:LeRobot (huggingface/lerobot) — [github.com/huggingface/lerobot](https://github.com/huggingface/lerobot)
- **② 介绍**:端到端开源机器人学习平台(Hugging Face 机器人生态核心):统一数据集格式、机器人硬件适配、策略训练与评测;覆盖操作/模仿学习/多模态感知多个细分方向;社区活跃度极高,2026-11-02 当天有新推送。
- **③ 代表性内容**:
  - **LeRobot — 开源机器人学习一站式框架** — 用途:从数据采集到策略部署的开放机器人学习工具链,常被用于 VLA/模仿学习教学与实验复现;28,633⭐,最近推送 2026-11-02(Apache-2.0);活跃维护者证据:/repos/huggingface/lerobot/contributors?per_page=5 → imstevenpmwork 375 / aliberts 223 / Cadene 210 / alexander-soare 198 commits [github.com/huggingface/lerobot](https://github.com/huggingface/lerobot)
- **④ 推荐理由**:本领域 star 最高、使用面最广的具身学习开源框架,横跨 6 个细分方向中至少 3 个,是板块 5「代表性项目」的锚点之一。
- **⑤ 访问入口**:[github.com/huggingface/lerobot](https://github.com/huggingface/lerobot) · 追踪:Repo Watch:github.com/huggingface/lerobot(Code → Watch)+ Release/PR 路径 /huggingface/lerobot/releases(类型:可关注)

### 5.5 openpi (Physical-Intelligence/openpi)(`项目`)
- **① 源**:openpi (Physical-Intelligence/openpi) — [github.com/Physical-Intelligence/openpi](https://github.com/Physical-Intelligence/openpi)
- **② 介绍**:π0/π0.5 的开放实现:VLA 模型权重 + 预训练数据管线 + 训练/微调代码 + 常用机器人硬件适配;定位:模仿学习与 VLA 的工业开放基线;2026-08 有活跃推送。
- **③ 代表性内容**:
  - **openpi — 开放 VLA 参考实现** — 用途:复现/微调 π 系列 VLA、作为机器人策略基线;14,491⭐,最近推送 2026-08-24(Apache-2.0);维护者证据:/repos/Physical-Intelligence/openpi/contributors?per_page=5 → kvablack 46 / uzhilinsky 27 / kpertsch 21 / jimmyt857 20 / arhanjain 16 commits [github.com/Physical-Intelligence/openpi](https://github.com/Physical-Intelligence/openpi)
- **④ 推荐理由**:模仿学习与 VLA 细分方向的开放基线:论文与社区常以其为对比或微调起点,且权重+代码+数据管线全开放,复用价值高。
- **⑤ 访问入口**:[github.com/Physical-Intelligence/openpi](https://github.com/Physical-Intelligence/openpi) · 追踪:Repo Watch:github.com/Physical-Intelligence/openpi(Code → Watch)+ Release 路径 /Physical-Intelligence/openpi/releases(类型:可关注)

### 5.6 NVIDIA Isaac GR00T (NVIDIA/Isaac-GR00T)(`项目`)
- **① 源**:NVIDIA Isaac GR00T (NVIDIA/Isaac-GR00T) — [github.com/NVIDIA/Isaac-GR00T](https://github.com/NVIDIA/Isaac-GR00T)
- **② 介绍**:NVIDIA 通用机器人基础模型 GR00T(N1.7):开放权重 + 推理/训练工具链,面向人形机器人与双臂操作的多模态具身基础模型;2026-10-29 有推送,迭代活跃。
- **③ 代表性内容**:
  - **Isaac-GR00T — 通用机器人基础模型** — 用途:人形/双臂任务的 VLA 基础模型(权重开放,可接自家机器人做微调整);8,298⭐,最近推送 2026-10-29(Apache-2.0);维护者证据:/repos/NVIDIA/Isaac-GR00T/contributors?per_page=5 → youliangtan 33 / ryhalabi 24 / HuFY-dev 16 commits [github.com/NVIDIA/Isaac-GR00T](https://github.com/NVIDIA/Isaac-GR00T)
- **④ 推荐理由**:人形机器人 + 开放基础模型权重的双重代表,工业侧具身开放生态的枢纽项目之一,覆盖人形/基础模型/操作三个细分方向。
- **⑤ 访问入口**:[github.com/NVIDIA/Isaac-GR00T](https://github.com/NVIDIA/Isaac-GR00T) · 追踪:Repo Watch:github.com/NVIDIA/Isaac-GR00T(Code → Watch)+ Release 路径 /NVIDIA/Isaac-GR00T/releases(类型:可关注)

### 5.7 robosuite (ARISE-Initiative/robosuite)(`项目`)
- **① 源**:robosuite (ARISE-Initiative/robosuite) — [github.com/ARISE-Initiative/robosuite](https://github.com/ARISE-Initiative/robosuite)
- **② 介绍**:模块化机器人操作仿真框架与 benchmark:多机器人/多任务环境,用于策略训练与 Sim2Real 评测;学术社区长期维护,2026-07-11 有推送。
- **③ 代表性内容**:
  - **robosuite — 操作仿真框架与 benchmark** — 用途:操作/仿真 Sim2Real 方向的开源仿真底座,大量机器人学习论文在其上训练与评测;2,691⭐,最近推送 2026-07-11;许可为自定义(license.txt 不在 SPDX 识别集,GitHub 标注 NOASSERTION);维护者证据:/repos/ARISE-Initiative/robosuite/contributors?per_page=5 → kevin-thankyou-lin 376 / snasiriany 227 / zhuyifengzju 133 / cremebrule 133 commits [github.com/ARISE-Initiative/robosuite](https://github.com/ARISE-Initiative/robosuite)
- **④ 推荐理由**:仿真 Sim2Real + 操作细分方向被复用度最高的开源仿真框架之一,代表「常被复用的仿真环境」类资源。
- **⑤ 访问入口**:[github.com/ARISE-Initiative/robosuite](https://github.com/ARISE-Initiative/robosuite) · 追踪:Repo Watch:github.com/ARISE-Initiative/robosuite(Code → Watch)+ Release 路径 /ARISE-Initiative/robosuite/releases(类型:可关注)

### 5.8 OpenVLA (openvla/openvla)(`项目`)
- **① 源**:OpenVLA (openvla/openvla) — [github.com/openvla/openvla](https://github.com/openvla/openvla)
- **② 介绍**:OpenVLA:7B 视觉-语言-动作(VLA)模型的学术开源实现,开放权重与训练/评测代码;VLA 细分方向被引用与 benchmark 最多的开放模型之一;注意:最近推送停在 2025-03-23(约 19 个月无新活动)。
- **③ 代表性内容**:
  - **OpenVLA — 开放 VLA 学术基线** — 用途:VLA 对比/复现与微调起点(大量后续工作以其为 baseline);7,246⭐,最近推送 2025-03-23(MIT);维护者证据:/repos/openvla/openvla/contributors?per_page=5 → moojink 40 / siddk 19 / kpertsch 3 commits;is_classic=true(经典基线,超窗收录并如实标注日期) [github.com/openvla/openvla](https://github.com/openvla/openvla)
- **④ 推荐理由**:VLA 方向的学术代表,引用与复现价值高(经典基线豁免近期时间窗);但近期无活跃开发,追踪价值低于前四个项目,已如实标注停滞状态。
- **⑤ 访问入口**:[github.com/openvla/openvla](https://github.com/openvla/openvla) · 追踪:Repo Watch:github.com/openvla/openvla(Code → Watch)+ Release 路径 /openvla/openvla/releases(低优先级:仓库约 19 个月无推送)(类型:可关注)

## 6. 产业与组织信息源

> 目标:组织 2~4 个;会议/展会 3~5 个(与组织分开);近期动态 3~5 条(近 6 个月,不足不凑数;会议前瞻豁免)。

### 6.1 IEEE Robotics and Automation Society (IEEE RAS)(`组织`)
- **① 源**:IEEE Robotics and Automation Society (IEEE RAS) — [www.ieee-ras.org/](https://www.ieee-ras.org/)
- **② 介绍**:IEEE 机器人与自动化学会,机器人学术与产业标准/旗舰活动母体(主办 ICRA、IROS 等),含 Latest News / Newsletter / Events Calendar 等持续更新频道。
- **③ 代表性内容**:
  - **RAS Conf(会议体系): ICRA 2027(2027-05-24~28, 首尔)、IROS(官网当前站点暂不可用, 见 verification.notes)** · (2027) — 领域旗舰会议主办者, 是追踪 ICRA/IROS 日程与政策的官方节点 [2027.ieee-icra.org/](https://2027.ieee-icra.org/)
  - **RAS Newsletter / Latest News(官网 News & Events 板块)** — 学会动态、技术委员会与会议政策的官方发布渠道
- **④ 推荐理由**:机器人领域最权威的学术-产业伞形组织,ICRA/IROS/CoRL 相关活动的官方入口,适合长期跟踪行业政策与会议日历。
- **⑤ 访问入口**:[www.ieee-ras.org/latest-news/](https://www.ieee-ras.org/latest-news/) · 追踪:官网 News & Events → Latest News 与 Newsletter 订阅;Events Calendar(手动查看)(类型:可直接订阅)

### 6.2 Unitree Robotics(宇树科技)(`组织`)
- **① 源**:Unitree Robotics(宇树科技) — [www.unitree.com/](https://www.unitree.com/)
- **② 介绍**:中国人形/四足机器人头部企业,产品线覆盖 H2/H1/G1/R1 人形机器人与 Go2 四足,具身智能商业化最活跃公司之一;官网含 News Center 持续更新。
- **③ 代表性内容**:
  - **H2 Plus / G1 / H1 人形机器人产品线** — G1 起价约 $16K 的人形机器人代理产品,面向科研与工业 [www.unitree.com/](https://www.unitree.com/)
  - **Unitree Announces H2 Plus, an NVIDIA Isaac GR00T Reference Humanoid Robot for Academic Research(2026-06-01)** · 2026-06-01 — 与 NVIDIA Isaac GR00T 生态结合的科研参考人形,窗口期内重要产品发布 [www.unitree.com/news/](https://www.unitree.com/news/)
  - **Kung Fu Meets Spring, Unitree SFG Robots Present 'Cyber Real Kung Fu'(2026-05-31)** · 2026-05-31 — 春晚机器人表演后的媒体动态,显示其运动控制展示能力 [www.unitree.com/news/38](https://www.unitree.com/news/38)
- **④ 推荐理由**:具身智能/人形机器人商业化的标杆中国企业,产品化与迭代速度快,官网新闻中心可直接跟踪。
- **⑤ 访问入口**:[www.unitree.com/news/](https://www.unitree.com/news/) · 追踪:官网 News Center(人工查看);无公开 RSS(类型:人工查看)

### 6.3 Figure (Figure AI)(`组织`)
- **① 源**:Figure (Figure AI) — [www.figure.ai/](https://www.figure.ai/)
- **② 介绍**:美国通用人形机器人头部公司,Figure 03 / Helix VLA 模型 / Index 物理数据集构成其技术主线;官网 News 按周高频更新。
- **③ 代表性内容**:
  - **Helix 2.5: Zero-Shot 30-Home Generalization(2026-09-17)** · 2026-09-17 — VLA 模型零样本跨家庭泛化,具身智能 VLA 方向重要进展 [www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization)
  - **Introducing Index: Building The World's Largest and Most Diverse Physical Dataset(2026-08-25)** · 2026-08-25 — 自研具身训练数据采集管线,数据壁垒动作 [www.figure.ai/news/introducing-index](https://www.figure.ai/news/introducing-index)
  - **F.03 Arrives at BMW(2026-06-30)** · 2026-06-30 — Figure 03 进驻 BMW Spartanburg 工厂,继 2025 年 F.02 参与 3 万辆汽车装配后的商业化里程碑 [www.figure.ai/news/f-03-at-bmw](https://www.figure.ai/news/f-03-at-bmw)
- **④ 推荐理由**:人形机器人 + VLA + 数据采集三线推进,窗口内动态密集且全部来自官网一手来源,是产业追踪首选。
- **⑤ 访问入口**:[www.figure.ai/news](https://www.figure.ai/news) · 追踪:官网 News 列表(含日期倒序,人工查看);页脚有 Newsletter 订阅(类型:人工查看)

### 6.4 Boston Dynamics(`组织`)
- **① 源**:Boston Dynamics — [bostondynamics.com/](https://bostondynamics.com/)
- **② 介绍**:美国老牌机器人公司(现代集团旗下),Spot/Stretch/Atlas/Orbit 产品线覆盖工业巡检、仓储与通用人形;官网 News 为官方一手动态源。
- **③ 代表性内容**:
  - **Boston Dynamics Opens Robotics Metaplant Application Center to Train Humanoid Robots for Manufacturing Tasks(2026-09-21)** · 2026-09-21 — 为通用人形机器人(Atlas)训练制造任务的应用中心,窗口内重要产品/战略动作 [自检:原文详情页 404,降级为 /news 栏目页入口] [bostondynamics.com/news](https://bostondynamics.com/news)
  - **Boston Dynamics Appoints Rohit Prasad as Chief Executive Officer(2026-10-06)** · 2026-10-06 — CEO 更替,公司战略调整信号 [bostondynamics.com/news/boston-dynamics-appoints-rohit-prasad-as-chief-executive-officer/](https://bostondynamics.com/news/boston-dynamics-appoints-rohit-prasad-as-chief-executive-officer/)
- **④ 推荐理由**:工业机器人与通用人形双线代表企业,窗口内有人形训练中心与 CEO 变更两条高信号动态。
- **⑤ 访问入口**:[bostondynamics.com/news/](https://bostondynamics.com/news/) · 追踪:官网 News(人工查看)(类型:人工查看)

### 6.5 ICRA 2027(IEEE International Conference on Robotics and Automation)(`会议/展会`)
- **① 源**:ICRA 2027(IEEE International Conference on Robotics and Automation) — [2027.ieee-icra.org/](https://2027.ieee-icra.org/)
- **② 介绍**:IEEE RAS 旗舰会议,机器人领域规模最大、覆盖最全的国际年会;2027 届主办地韩国首尔。
- **③ 代表性内容**:
  - **ICRA 2027: 24–28 May 2027, Seoul, South Korea(即将举办, 日期以官网为准)** · (2027) · 2027-05-24 — 关注点: 领域年度风向标,论文/竞赛/workshop 全谱系,产业界(含中国人形机器人企业)集中展示窗口 [2027.ieee-icra.org/about/](https://2027.ieee-icra.org/about/)
- **④ 推荐理由**:机器人领域第一梯队年会,投稿与参会覆盖操作/导航/VLA 全方向,必备跟踪。
- **⑤ 访问入口**:[2027.ieee-icra.org/](https://2027.ieee-icra.org/) · 追踪:官网 About/Program 页(人工查看日历);官网已有 'Call for Papers - Submission Closed', 说明 2027 届筹备进行中(类型:人工查看)

### 6.6 CoRL 2026(Conference on Robot Learning)(`会议/展会`)
- **① 源**:CoRL 2026(Conference on Robot Learning) — [www.corl.org/](https://www.corl.org/)
- **② 介绍**:机器人学习(Robot Learning)旗舰会议,ML 与机器人交叉方向的顶级论坛;本届在美国德克萨斯州奥斯汀举办。
- **③ 代表性内容**:
  - **CoRL 2026: November 9–12, 2026, Austin, Texas, US(即将举办/本月举行, 日期以官网为准)** · (2026) · 2026-11-09 — 关注点: 模仿学习/VLA/robot learning 主阵地,接收论文列表已于 2026-10-19 公布,正值窗口期 [www.corl.org/](https://www.corl.org/)
- **④ 推荐理由**:与 VLA/模仿学习方向垂直度最高的顶会,官网更新频率极高(公告日历逐周更新)。
- **⑤ 访问入口**:[www.corl.org/](https://www.corl.org/) · 追踪:官网 Announcements 页(重要日期逐条列出,人工查看)(类型:人工查看)

### 6.7 Robotics: Science and Systems(RSS)(`会议/展会`)
- **① 源**:Robotics: Science and Systems(RSS) — [roboticsconference.org/2026](https://roboticsconference.org/2026)
- **② 介绍**:机器人系统领域顶尖会议(由大学轮值主办,RSS Foundation 支持),2026 年第 XXII 届在澳大利亚悉尼 UT Sydney 举行;历年 proceedings 见 roboticsproceedings.org。
- **③ 代表性内容**:
  - **RSS 2026: July 13–17, 2026, University of Technology Sydney, Australia(窗口内已举办; 官网仍为当前届入口)** · (2026) · 2026-07-13 — 关注点: 系统性/硬件-in-the-loop 方向最强会议,历年收录系统级创新 [roboticsconference.org/2026](https://roboticsconference.org/2026)
- **④ 推荐理由**:系统级机器人方向顶会,与 ICRA/CoRL 互补;官网与 proceedings 页均可长期跟踪。
- **⑤ 访问入口**:[www.roboticsproceedings.org/](https://www.roboticsproceedings.org/) · 追踪:roboticsproceedings.org 逐年入口 + 各届 conference web site 链接(人工查看)(类型:人工查看)

### 6.8 IROS(IEEE/RSJ International Conference on Intelligent Robots and Systems)(`会议/展会`)
- **① 源**:IROS(IEEE/RSJ International Conference on Intelligent Robots and Systems) — [www.iros.org/](https://www.iros.org/)
- **② 介绍**:IEEE RAS 与日本 RSJ 联合主办的年度旗舰会议,与 ICRA 并列为机器人两大年会,覆盖智能系统全方向。
- **③ 代表性内容**:
  - **IROS(下一届): 官网当前不可用, 具体日期/地点未能以官网核验(TBA)** · (TBA) · TBA — 关注点: 年度旗舰会议, 日程以 IEEE RAS Events Calendar 与 IROS 官网(恢复后)为准 [www.iros.org/](https://www.iros.org/)
- **④ 推荐理由**:机器人两大旗舰年会之一,必须列入;本届官网暂不可用故日期标 TBA, 不编造。
- **⑤ 访问入口**:[www.ieee-ras.org/events/?view=calendar](https://www.ieee-ras.org/events/?view=calendar) · 追踪:IEEE RAS Events Calendar(人工查看)+ iros.org 官网(恢复后)(类型:人工查看)

### 6.9 世界机器人大会(World Robot Conference, WRC)(`会议/展会`)
- **① 源**:世界机器人大会(World Robot Conference, WRC) — [www.worldrobotconference.com/](https://www.worldrobotconference.com/)
- **② 介绍**:中国国家级机器人年度大会(论坛+博览会+大赛),自 2015 年起在北京举办,累计 2240+ 嘉宾、1240+ 参展企业、超 130 万观众;2026 届于 8 月在北京举行并已闭幕(官网新闻 2026-08-27 报道开幕式, 2026-08-28 报道学术分会议)。
- **③ 代表性内容**:
  - **媒体关注｜2026世界机器人大会在京开幕(2026-08-27)** · 2026-08-27 — 官网新闻中心条目, 2026 届开幕报道 [www.worldrobotconference.com/news/3656.html](https://www.worldrobotconference.com/news/3656.html)
  - **2026世界机器人大会先进机器人与自动化学术会议(WRC SARA)在京举办(2026-08-28)** · 2026-08-28 — IEEE RAS 技术支持的学术分会议, Gordon Cheng 等作主题报告 [www.worldrobotconference.com/news/3660.html](https://www.worldrobotconference.com/news/3660.html)
- **④ 推荐理由**:中国具身智能产业最集中的年度展会/论坛,人形机器人企业集中展示(与 WRC/世界机器人博览会同体),国内视角必备。
- **⑤ 访问入口**:[www.worldrobotconference.com/](https://www.worldrobotconference.com/) · 追踪:官网新闻中心(人工查看); 每年 8 月前后(类型:人工查看)

### 6.10 动态: Figure Helix 2.5 — Zero-Shot 30-Home Generalization(`产业动态`)
- **① 源**:动态: Figure Helix 2.5 — Zero-Shot 30-Home Generalization — [www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization)
- **② 介绍**:Figure 人形 VLA 模型升级: 机器人可在陌生家庭零样本执行整理任务, 强调从'学会该处'到'泛化到任意处'的跨越。
- **③ 代表性内容**:
  - **Helix 2.5 发布(2026-09-17)** · 2026-09-17 — VLA/具身方向窗口内顶级产品进展, 直接对应'模仿学习与 VLA'细分 [www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization](https://www.figure.ai/news/helix-2-5-zero-shot-30-home-generalization)
- **④ 推荐理由**:VLA 泛化能力是具身智能核心指标, 该进展具风向标意义。
- **⑤ 访问入口**:[www.figure.ai/news](https://www.figure.ai/news) · 追踪:Figure 官网 News 页(类型:人工查看)

### 6.11 动态: Figure Index — 世界最大最多样物理机器人训练数据集(`产业动态`)
- **① 源**:动态: Figure Index — 世界最大最多样物理机器人训练数据集 — [www.figure.ai/news/introducing-index](https://www.figure.ai/news/introducing-index)
- **② 介绍**:Figure 退出隐身模式, 公布自研 Index 具身数据采集管线: 在全球真实环境采样物理数据, 构建通用机器人训练数据集。
- **③ 代表性内容**:
  - **Introducing Index(2026-08-25)** · 2026-08-25 — 具身智能数据壁垒动作, 对应'多模态感知/数据'细分 [www.figure.ai/news/introducing-index](https://www.figure.ai/news/introducing-index)
- **④ 推荐理由**:数据是具身智能规模化关键瓶颈, Figure 的自采管线具产业信号意义。
- **⑤ 访问入口**:[www.figure.ai/news](https://www.figure.ai/news) · 追踪:Figure 官网 News 页(类型:人工查看)

### 6.12 动态: Unitree H2 Plus — NVIDIA Isaac GR00T 科研参考人形机器人(`产业动态`)
- **① 源**:动态: Unitree H2 Plus — NVIDIA Isaac GR00T 科研参考人形机器人 — [www.unitree.com/news/](https://www.unitree.com/news/)
- **② 介绍**:宇树发布 H2 Plus, 定位为 NVIDIA Isaac GR00T 生态的科研参考人形机器人, 面向学术研究与具身智能开发。
- **③ 代表性内容**:
  - **Unitree Announces H2 Plus(2026-06-01)** · 2026-06-01 — 国产头部企业 + NVIDIA 生态的产品联合, 人形机器人科研基础设施信号 [www.unitree.com/news/](https://www.unitree.com/news/)
- **④ 推荐理由**:人形机器人商业化 + 生态合作代表动作, 窗口内中国头部企业重要产品发布。
- **⑤ 访问入口**:[www.unitree.com/news/](https://www.unitree.com/news/) · 追踪:宇树官网 News Center(类型:人工查看)

### 6.13 动态: Boston Dynamics 开通 Robotics Metaplant 应用中心(通用人形制造任务训练)(`产业动态`)
- **① 源**:动态: Boston Dynamics 开通 Robotics Metaplant 应用中心(通用人形制造任务训练) — [bostondynamics.com/news](https://bostondynamics.com/news)
- **② 介绍**:Boston Dynamics 开设 Metaplant 应用中心, 用于训练通用人形机器人(Atlas)执行制造任务, 标志其人形商业化从研发走向量产训练。
- **③ 代表性内容**:
  - **Opens Robotics Metaplant Application Center(2026-09-21)** · 2026-09-21 — 通用人形从展示到制造场景训练的关键一步 [自检:原文详情页 404,降级为 /news 栏目页入口] [自检:原文详情页 404,来源降级为 /news 栏目页] [bostondynamics.com/news](https://bostondynamics.com/news)
- **④ 推荐理由**:老牌机器人巨头的人形转型动作, 对'人形机器人'与'操作'方向具风向标意义。
- **⑤ 访问入口**:[bostondynamics.com/news/](https://bostondynamics.com/news/) · 追踪:Boston Dynamics 官网 News(类型:人工查看)

### 6.14 动态: 2026 世界机器人大会(WRC)在京举行并闭幕(`产业动态`)
- **① 源**:动态: 2026 世界机器人大会(WRC)在京举行并闭幕 — [www.worldrobotconference.com/news/3656.html](https://www.worldrobotconference.com/news/3656.html)
- **② 介绍**:2026 世界机器人大会于 8 月在北京亦创国际会展中心举行(论坛+博览会+大赛), 开幕报道 2026-08-27, 学术分会议 2026-08-28, 官网确认已圆满闭幕; 1240+ 参展企业、国际专家评价'中国机器人年年跃升'。
- **③ 代表性内容**:
  - **媒体关注｜2026世界机器人大会在京开幕(2026-08-27)** · 2026-08-27 — 国内具身智能产业年度集中展示, 与'人形机器人/展会'方向直接对应 [www.worldrobotconference.com/news/3656.html](https://www.worldrobotconference.com/news/3656.html)
  - **2026世界机器人大会先进机器人与自动化学术会议(WRC SARA)(2026-08-28)** · 2026-08-28 — IEEE RAS 技术支持, Gordon Cheng 等作主题报告 [www.worldrobotconference.com/news/3660.html](https://www.worldrobotconference.com/news/3660.html)
- **④ 推荐理由**:中国具身智能产业年度核心事件, 官方一手来源, 窗口内重要展会动态。
- **⑤ 访问入口**:[www.worldrobotconference.com/](https://www.worldrobotconference.com/) · 追踪:WRC 官网新闻中心(类型:人工查看)

## 7. 持续追踪清单

> 机制在、监控不在:本表只交付追踪入口,不代做订阅/推送/监控。

| # | 信息源 | 板块 | 追踪入口 | 追踪方式 | 入口类型 | 优先级 |
|---|---|---|---|---|---|---|
| 1 | arXiv (cs.RO — Robotics) | 1 | [rss.arxiv.org/rss/cs.RO](https://rss.arxiv.org/rss/cs.RO) | 订阅(RSS/Newsletter) | 可直接订阅 | P0 |
| 2 | Robotics: Science and Systems (RSS) — proceedings | 1 | [roboticsproceedings.org/](https://roboticsproceedings.org/) | 定期检索(检索式) | 可重复检索 | P0 |
| 3 | IEEE Robotics and Automation Letters (RA-L) | 1 | [api.openalex.org/works?filter=primary_location.source.id:openalex.org/sources/S4210169774&sort=publication_date:desc&per-page=25](https://api.openalex.org/works?filter=primary_location.source.id:https://openalex.org/sources/S4210169774&sort=publication_date:desc&per-page=25) | 定期检索(检索式) | 可重复检索 | P0 |
| 4 | Conference on Robot Learning (CoRL) — PMLR volumes | 1 | [proceedings.mlr.press/](https://proceedings.mlr.press/) | 定期检索(检索式) | 可重复检索 | P0 |
| 5 | RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control | 1 | [arxiv.org/abs/2307.15818](https://arxiv.org/abs/2307.15818) | 人工查看 | 人工查看 | P0 |
| 6 | Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (ACT) | 1 | [doi.org/10.15607/rss.2023.xix.016](https://doi.org/10.15607/rss.2023.xix.016) | 人工查看 | 人工查看 | P0 |
| 7 | Open X-Embodiment (OXE) — Google DeepMind 官方托管仓库 | 2 | [github.com/google-deepmind/open_x_embodiment](https://github.com/google-deepmind/open_x_embodiment) | 关注(Watch/社交) | 可关注 | P0 |
| 8 | RoboCasa (含 RoboCasa365) | 2 | [robocasa.ai/](https://robocasa.ai/) | 人工查看 | 人工查看 | P0 |
| 9 | ManiSkill 3 | 2 | [maniskill.readthedocs.io/en/latest/](https://maniskill.readthedocs.io/en/latest/) | 人工查看 | 人工查看 | P0 |
| 10 | CALVIN (Composing Actions from Language and Vision) | 2 | [github.com/mees/calvin](https://github.com/mees/calvin) | 关注(Watch/社交) | 可关注 | P0 |
| 11 | Sergey Levine | 3 | [cs.berkeley.edu/~svlevine/](http://cs.berkeley.edu/~svlevine/) | 关注(Watch/社交) | 可关注 | P0 |
| 12 | Pieter Abbeel | 3 | [www.cs.berkeley.edu/~pabbeel/](https://www.cs.berkeley.edu/~pabbeel/) | 关注(Watch/社交) | 可关注 | P0 |
| 13 | Open X-Embodiment (OXE) 数据集 | 2 | [arxiv.org/abs/2310.08864](https://arxiv.org/abs/2310.08864) | 定期检索(检索式) | 可重复检索 | P1 |
| 14 | DROID (Distributed Robot Interaction Dataset) | 2 | [droid-dataset.github.io/](https://droid-dataset.github.io/) | 人工查看 | 人工查看 | P1 |
| 15 | AgiBot World | 2 | [agibot-world.com/](https://agibot-world.com/) | 人工查看 | 人工查看 | P1 |
| 16 | RH20T | 2 | [rh20t.github.io/](https://rh20t.github.io/) | 人工查看 | 人工查看 | P1 |
| 17 | Chelsea Finn | 3 | [profiles.stanford.edu/chelsea-finn](https://profiles.stanford.edu/chelsea-finn) | 定期检索(检索式) | 可重复检索 | P1 |
| 18 | Kevin Zakka | 3 | [kzakka.com/](https://kzakka.com/) | 关注(Watch/社交) | 可关注 | P1 |
| 19 | Karol Hausman | 3 | [karolhausman.github.io/](https://karolhausman.github.io/) | 定期检索(检索式) | 可重复检索 | P1 |
| 20 | RoboHub | 4 | [robohub.org/feed/](https://robohub.org/feed/) | 订阅(RSS/Newsletter) | 可直接订阅 | P1 |
| 21 | IEEE Spectrum: Robotics | 4 | [spectrum.ieee.org/feeds/topic/robotics.rss](https://spectrum.ieee.org/feeds/topic/robotics.rss) | 订阅(RSS/Newsletter) | 可直接订阅 | P1 |
| 22 | 机器人大讲堂 (Leaderobot) | 4 | [www.leaderobot.com/news](https://www.leaderobot.com/news) | 人工查看 | 人工查看 | P1 |
| 23 | 量子位 QbitAI(机器人 tag 页) | 4 | [www.qbitai.com/feed](https://www.qbitai.com/feed) | 订阅(RSS/Newsletter) | 可直接订阅 | P1 |
| 24 | LeRobot (huggingface/lerobot) | 5 | [github.com/huggingface/lerobot](https://github.com/huggingface/lerobot) | 关注(Watch/社交) | 可关注 | P1 |
| 25 | openpi (Physical-Intelligence/openpi) | 5 | [github.com/Physical-Intelligence/openpi](https://github.com/Physical-Intelligence/openpi) | 关注(Watch/社交) | 可关注 | P1 |
| 26 | NVIDIA Isaac GR00T (NVIDIA/Isaac-GR00T) | 5 | [github.com/NVIDIA/Isaac-GR00T](https://github.com/NVIDIA/Isaac-GR00T) | 关注(Watch/社交) | 可关注 | P1 |
| 27 | Physical-Intelligence (GitHub Organization) | 5 | [github.com/Physical-Intelligence](https://github.com/Physical-Intelligence) | 关注(Watch/社交) | 可关注 | P1 |
| 28 | NVIDIA (GitHub Organization,机器人/具身相关仓库) | 5 | [github.com/NVIDIA](https://github.com/NVIDIA) | 关注(Watch/社交) | 可关注 | P1 |
| 29 | ARISE Initiative (GitHub Organization) | 5 | [github.com/ARISE-Initiative](https://github.com/ARISE-Initiative) | 关注(Watch/社交) | 可关注 | P1 |
| 30 | robosuite (ARISE-Initiative/robosuite) | 5 | [github.com/ARISE-Initiative/robosuite](https://github.com/ARISE-Initiative/robosuite) | 关注(Watch/社交) | 可关注 | P1 |
| 31 | OpenVLA (openvla/openvla) | 5 | [github.com/openvla/openvla](https://github.com/openvla/openvla) | 关注(Watch/社交) | 可关注 | P1 |
| 32 | IEEE Robotics and Automation Society (IEEE RAS) | 6 | [www.ieee-ras.org/latest-news/](https://www.ieee-ras.org/latest-news/) | 订阅(RSS/Newsletter) | 可直接订阅 | P1 |
| 33 | ICRA 2027(IEEE International Conference on Robotics and Automation) | 6 | [2027.ieee-icra.org/](https://2027.ieee-icra.org/) | 人工查看 | 人工查看 | P1 |
| 34 | CoRL 2026(Conference on Robot Learning) | 6 | [www.corl.org/](https://www.corl.org/) | 人工查看 | 人工查看 | P1 |
| 35 | Robotics: Science and Systems(RSS) | 6 | [www.roboticsproceedings.org/](https://www.roboticsproceedings.org/) | 人工查看 | 人工查看 | P1 |
| 36 | IROS(IEEE/RSJ International Conference on Intelligent Robots and Systems) | 6 | [www.ieee-ras.org/events/?view=calendar](https://www.ieee-ras.org/events/?view=calendar) | 人工查看 | 人工查看 | P1 |
| 37 | 世界机器人大会(World Robot Conference, WRC) | 6 | [www.worldrobotconference.com/](https://www.worldrobotconference.com/) | 人工查看 | 人工查看 | P1 |
| 38 | Unitree Robotics(宇树科技) | 6 | [www.unitree.com/news/](https://www.unitree.com/news/) | 人工查看 | 人工查看 | P1 |
| 39 | Figure (Figure AI) | 6 | [www.figure.ai/news](https://www.figure.ai/news) | 人工查看 | 人工查看 | P1 |
| 40 | Boston Dynamics | 6 | [bostondynamics.com/news/](https://bostondynamics.com/news/) | 人工查看 | 人工查看 | P1 |
| 41 | DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset | 1 | [doi.org/10.15607/rss.2024.xx.120](https://doi.org/10.15607/rss.2024.xx.120) | 人工查看 | 人工查看 | P2 |
| 42 | OpenVLA: An Open-Source Vision-Language-Action Model | 1 | [arxiv.org/abs/2406.09246](https://arxiv.org/abs/2406.09246) | 人工查看 | 人工查看 | P2 |
| 43 | π₀: A Vision-Language-Action Flow Model for General Robot Control | 1 | [doi.org/10.15607/rss.2025.xxi.010](https://doi.org/10.15607/rss.2025.xxi.010) | 人工查看 | 人工查看 | P2 |

入口类型:可直接订阅(RSS/Newsletter)· 可关注(GitHub Watch/社交/Scholar)· 可重复检索(arXiv 等检索式)· 人工查看(官网/日历)。无官方订阅能力的源不编造订阅地址,给可重复检索/人工入口。

## 8. 附录:检索日志与自检

### 8.1 检索日志(摘要;全文见同目录 `.audit.json`)

- 关键词、各板块候选/入选/淘汰统计、异常与配额:见 audit 文件。

### 8.2 内置自检(交付前轻量检查)

- 链接:共 134,PASS 125 / WARN 9 / FAIL 0
- 论文/数据集元数据核验:28 项,异常 0 项
- 失败处置:无
- 说明:自检只保证交付物自身干净;L1/L2 质量评测是独立评测体系的职责,不随每次运行执行。
