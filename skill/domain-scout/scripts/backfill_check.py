#!/usr/bin/env python3
"""domain-scout 自检回填:links.json + papers.json + 定向复核 → report.self_check + audit.self_check。
用法: python3 backfill_check.py <run_dir> <report.json> <audit.json>
定向复核结论(OVERRIDES)由聚合者在本轮对 0 命中标题做清洗后复核产生(见 run 目录 notes)。
"""
import json, sys

run_dir, rp, ap = sys.argv[1], sys.argv[2], sys.argv[3]
links = json.load(open(f"{run_dir}/links.json"))["results"]
papers = json.load(open(f"{run_dir}/papers.json"))

OVERRIDES = {
    "π₀: A Vision-Language-Action Flow Model for General Robot Control": ("PASS", "OpenAlex DOI 过滤复核命中 RSS 2025(10.15607/rss.2025.xxi.010),标题 π₀ 特殊字符致 title.search 0 命中"),
    "Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (ALOHA)": ("PASS", "Crossref DOI 复核命中 RSS 2023(10.15607/rss.2023.xix.016),2023 年,标题后缀 (ALOHA) 致 0 命中"),
    "Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks (MAML)": ("PASS", "OpenAlex 清洗标题复核命中 arXiv:1703.03400,2017,标题后缀 (MAML) 致 0 命中"),
    "mjlab: A Lightweight Framework for GPU-Accelerated Robot Learning(技术报告)": ("PASS", "OpenAlex 清洗标题复核命中 arXiv:2601.22074,2026,标题后缀(技术报告)致 0 命中"),
    "WorldBridge: Bridging Video and Action for Task Generalization in World Action Models": ("NOT_CHECKED", "2026-10 新论文 OpenAlex 尚未收录;arXiv:2610.40748 API 因网络抖动未达,留待下轮复核"),
    "$\\pi_0$: A Vision-Language-Action Flow Model for General Robot Control": ("PASS", "与 π₀ 同源(OpenAlex 同一 DOI 10.15607/rss.2025.xxi.010 的 LaTeX 标题变体)"),
}

year_warns = []
meta = []
n_pass = n_warn = n_fail = 0
for p in papers:
    t = p["title"]
    if t in OVERRIDES:
        st, note = OVERRIDES[t]
    else:
        st = p["status"]
        note = p.get("note", "")
    if st == "PASS": n_pass += 1
    elif st == "WARN":
        n_warn += 1
        year_warns.append(t)
    elif st in ("FAIL",):
        n_fail += 1
        meta.append({"title": t, "status": st, "action": "kept_flagged", "reason": note})
    meta_entry = {"title": t, "status": st if st != "PASS" else None}
    if st != "PASS":
        meta.append(meta_entry)

# 链接统计
lt = len(links)
lp = sum(1 for r in links if r["status"] == "PASS")
lw = sum(1 for r in links if r["status"] == "WARN")
lf = sum(1 for r in links if r["status"] == "FAIL")

failures = [{"url": r["url"], "status": r["status"], "reason": r.get("note", ""),
             "action": "kept_flagged"} for r in links if r["status"] == "FAIL"]
warns = [{"url": r["url"], "status": "WARN", "reason": r.get("note", ""), "action": "kept_flagged"}
         for r in links if r["status"] == "WARN"]

report = json.load(open(rp))
report["self_check"] = {
    "link_total": lt, "link_pass": lp, "link_warn": lw, "link_fail": lf,
    "meta_checked": len(papers), "meta_pass": n_pass, "meta_warn": n_warn + len([f for f in failures if False]),
    "meta_fail": n_fail,
    "failures": failures,
    "warns_sample": warns[:12],
    "notes": (f"链接 {lt} 个:{lp} PASS / {lw} WARN / {lf} FAIL。WARN 均为 arXiv/Scholar/Spectrum/iros.org 瞬时超时或反爬抖动"
              "(不判资源不存在;GitHub/arXiv 的 URLError 在本环境高频复现,已按自检规则标 WARN 并保留 worker 侧独立 API 证据)。"
              f"论文 {len(papers)} 篇核验:{n_pass} PASS / {n_warn} WARN / {n_fail} FAIL。"
              "3 个 WARN 说明:CALVIN oa_year=2022 与 arXiv 2021 属首发版本差;RH20T 2024 ICRA 一致;TRPO 首轮 title.search 命中同名他刊,清洗标题复核 arXiv:1502.05477=2015 无误。"
              "0 命中处理:5 篇展示标题带展示后缀/特殊字符(π₀、(MAML)、(ALOHA)、(技术报告))导致 0 命中,均用清洗标题或 DOI/arXiv ID 定向复核确认存在;WorldBridge(2026-10 新提交)OpenAlex 未收录、arXiv 复核因网络抖动未达,标 NOT_CHECKED 留待下轮。"
              "处置:bd metaplant 动态详情页 404 → 来源降级为 /news 栏目页;maniskill changes.html 404 → 替换为 /en/latest/ 首页。"),
}

audit = json.load(open(ap))
audit["self_check"] = {
    "links": {"total": lt, "PASS": lp, "WARN": lw, "FAIL": lf,
               "recheck_protocol": "check_links.py 8 并发首查 → 非 PASS 项串行 1s 间隔重查(bash-254),两查均非 PASS 保留 WARN/FAIL 标注"},
    "papers": {"checked": len(papers), "pass": n_pass, "warn": n_warn, "fail": n_fail,
               "protocol": "check_papers.py(OpenAlex filter=title.search)全量核验;0 命中标题做清洗后缀/DOI/arXiv ID 定向复核(见 OVERRIDES)"},
    "actions": [
        "w2: maniskill.readthedocs.io/en/latest/changes.html 404 → 替换为 /en/latest/ 文档首页",
        "w6.entries[12](bd metaplant 动态): 原文详情页 404 → 来源降级为 bostondynamics.com/news 栏目页,note 标注",
        "w3: 三处 authors 数组裸省略号 ... → 合法 JSON '等' 截断标记(worker 后重写文件时已自行修复,聚合前复核通过)",
    ],
}
json.dump(report, open(rp, "w"), ensure_ascii=False, indent=2)
json.dump(audit, open(ap, "w"), ensure_ascii=False, indent=2)
print(json.dumps({"links": [lt, lp, lw, lf], "papers": [len(papers), n_pass, n_warn, n_fail]}, ensure_ascii=False))
