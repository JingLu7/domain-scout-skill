#!/usr/bin/env python3
"""domain-scout 渲染器:由 <domain>.json(统一事实来源)生成 <domain>.md 报告。
用法: python3 render_md.py <report.json> <out.md>
"""
import json, sys, re

TT_ZH = {"subscribable": "可直接订阅", "followable": "可关注", "re-searchable": "可重复检索", "manual": "人工查看"}
ST_ZH = {"not_found": "未找到", "not_verified": "未验证", "not_applicable": "不适用"}
KIND_ZH = {"org": "组织", "conference": "会议/展会", "dynamic": "产业动态",
           "platform": "平台", "paper": "论文", "dataset": "数据集", "person": "人物",
           "article": "资讯文章", "project": "开源项目"}

def sec_title(i):
    return {1: "学术论文平台与关键论文", 2: "数据集与基准平台", 3: "领域重要人物",
            4: "行业资讯平台", 5: "开源项目与技术社区", 6: "产业与组织信息源"}[i]

def md_url(u):
    return u.replace("http://", "").replace("https://", "") if u else ""

def fmt_date(d):
    return d or ""

def render(rc, out):
    ov = rc.get("overview", {})
    L = []
    L.append(f"# {rc['domain']}｜领域信息源地图\n")
    L.append(f"> 由 domain-scout 生成 · run_id: `{rc['run_id']}` · 生成时间: {rc['generated_at']}  ")
    w = rc.get("weight", {})
    L.append(f"> 报告正文中文,官方名称与链接保留原文 · 学术/产业权重: {w.get('academic','0.5')}/{w.get('industry','0.5')}  ")
    L.append("> 状态词三分:未找到/未验证/不适用;403/429/登录墙/超时 ≠ 资源不存在(标 WARN)。\n")

    # 0 领域概览
    L.append("## 0. 领域概览\n")
    L.append(f"**定义**:{ov.get('definition','')}\n")
    L.append("**细分方向**:" + "、".join(ov.get("sub_directions", [])) + "\n")
    b = ov.get("boundaries", {})
    L.append("**边界**:\n")
    L.append(f"- 纳入:{'、'.join(b.get('includes', []))}")
    L.append(f"- 排除:{'、'.join(b.get('excludes', []))}\n")
    L.append(f"**检索策略**:{ov.get('search_strategy','')}\n")
    L.append(f"**门禁记录**:{ov.get('gate_decision','')}\n")
    if ov.get("known_limits"):
        L.append("**已知局限**:\n")
        for x in ov["known_limits"]:
            L.append(f"- {x}")
        L.append("")

    notes1 = "目标:平台 2~4 个;关键论文**板块合计** 3~5 篇(板块级总量,经典论文不受时间窗限制但须标注)。"
    notes2 = "目标:平台 2~4 个;重要数据集**板块合计** 3~5 个(含获取方式与许可限制)。"
    notes3 = "目标:3~5 位。**基础交付必须**:姓名/机构/方向/主页/关注入口;**增强可选**:仅高价值可核实近况才摘录动态。不强制每人有动态,不为凑数收录低价值动态。"
    notes4 = "目标:平台 2~4 个;每平台近期文章 1~2 条(近 3 个月,**新鲜度锚点:证明持续更新与报道质量,非热点综述**)。"
    notes5 = "目标:组织/代码空间 1~3 个;代表项目 3~5 个(不限 GitHub;star/最近推送/维护者均有 API 证据)。"
    notes6 = "目标:组织 2~4 个;会议/展会 3~5 个(与组织分开);近期动态 3~5 条(近 6 个月,不足不凑数;会议前瞻豁免)。"
    sect_notes = {1: notes1, 2: notes2, 3: notes3, 4: notes4, 5: notes5, 6: notes6}

    for sec in rc["sections"]:
        L.append(f"\n## {sec['section_id']}. {sec_title(sec['section_id'])}")
        L.append(f"\n> {sect_notes.get(sec['section_id'],'')}")
        if sec["status"] == "empty":
            es = sec.get("empty_statement", {})
            L.append("\n**本板块无合格信息源**。")
            L.append(f"- 状态:{ST_ZH.get(es.get('result',''), es.get('result',''))}")
            L.append(f"- 已尝试检索:{'、'.join(es.get('search_methods_tried', []))}")
            if es.get("closest_alternative"):
                L.append(f"- 最接近替代:{es['closest_alternative']}")
            if es.get("limits"):
                L.append(f"- 检索局限:{es['limits']}")
            continue
        entries = sec.get("entries", [])
        if not entries:
            L.append("\n(无条目)")
            continue
        for i, e in enumerate(entries, 1):
            kind = KIND_ZH.get(e.get("kind", ""), e.get("kind", ""))
            L.append(f"\n### {sec['section_id']}.{i} {e['name']}" + (f"(`{kind}`)" if kind else ""))
            L.append(f"- **① 源**:{e['name']} — [{md_url(e['url'])}]({e['url']})")
            L.append(f"- **② 介绍**:{e.get('intro','')}")
            rc_items = e.get("representative_content", [])
            if rc_items:
                L.append("- **③ 代表性内容**:")
                for c in rc_items:
                    year = c.get("year")
                    authors = ", ".join(c.get("authors", []))
                    meta = ""
                    if year or authors:
                        meta = " · " + " · ".join(x for x in [authors, f"({year})"] if x)
                    u = c.get("url")
                    cl = " · **经典/历史高价值**" if c.get("is_classic") else ""
                    date_note = f" · {c['date']}" if c.get("date") else ""
                    L.append(f"  - **{c['title']}**{meta}{cl}{date_note} — {c.get('note','')}" + (f" [{md_url(u)}]({u})" if u else ""))
            L.append(f"- **④ 推荐理由**:{e.get('reason','')}")
            acc = e.get("access", {})
            if acc.get("track_hint"):
                L.append(f"- **⑤ 访问入口**:[{md_url(acc['track_url'])}]({acc['track_url']}) · 追踪:{acc['track_hint']}(类型:{TT_ZH.get(acc.get('track_type',''),'')})")
            elif acc.get("track_url"):
                L.append(f"- **⑤ 访问入口**:[{md_url(acc['track_url'])}]({acc['track_url']})(类型:{TT_ZH.get(acc.get('track_type',''),'')})")
        # 板块级 note
        if sec.get("notes"):
            L.append(f"\n> 板块说明:{sec['notes']}")

    # 7 追踪清单
    L.append("\n## 7. 持续追踪清单\n")
    L.append("> 机制在、监控不在:本表只交付追踪入口,不代做订阅/推送/监控。\n")
    L.append("| # | 信息源 | 板块 | 追踪入口 | 追踪方式 | 入口类型 | 优先级 |")
    L.append("|---|---|---|---|---|---|---|")
    for i, t in enumerate(rc.get("tracking", []), 1):
        L.append(f"| {i} | {t['source_name']} | {t['section_id']} | [{md_url(t['track_url'])}]({t['track_url']}) | {t['track_method']} | {TT_ZH.get(t['track_type'], t['track_type'])} | {t['priority']} |")
    L.append("\n入口类型:可直接订阅(RSS/Newsletter)· 可关注(GitHub Watch/社交/Scholar)· 可重复检索(arXiv 等检索式)· 人工查看(官网/日历)。无官方订阅能力的源不编造订阅地址,给可重复检索/人工入口。")

    # 8 附录
    sc = rc.get("self_check", {})
    L.append("\n## 8. 附录:检索日志与自检\n")
    L.append("### 8.1 检索日志(摘要;全文见同目录 `.audit.json`)\n")
    L.append("- 关键词、各板块候选/入选/淘汰统计、异常与配额:见 audit 文件。")
    L.append(f"\n### 8.2 内置自检(交付前轻量检查)\n")
    L.append(f"- 链接:共 {sc.get('link_total','?')},PASS {sc.get('link_pass','?')} / WARN {sc.get('link_warn','?')} / FAIL {sc.get('link_fail','?')}")
    L.append(f"- 论文/数据集元数据核验:{sc.get('meta_checked','?')} 项,异常 {sc.get('meta_fail','?')} 项")
    L.append(f"- 失败处置:{'、'.join(x.get('action','') for x in sc.get('failures', [])) or '无'}")
    L.append("- 说明:自检只保证交付物自身干净;L1/L2 质量评测是独立评测体系的职责,不随每次运行执行。")

    open(out, "w").write("\n".join(L) + "\n")
    print(f"rendered {out}: {len(L)} lines")

if __name__ == "__main__":
    rc = json.load(open(sys.argv[1]))
    render(rc, sys.argv[2])
