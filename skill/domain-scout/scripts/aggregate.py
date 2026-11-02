#!/usr/bin/env python3
"""domain-scout Aggregator:合并 6 个 worker 结果 → report.json + audit.json(骨架)。
用法: python3 aggregate.py <run_dir> <run_id> <domain_name> <domain_slug>
- 读 w1..w6.json
- 生成 report.json(按 report.schema:overview/sections/tracking/self_check 占位)
- 生成 audit.json(按 audit.schema:plan 快照/各板块查询/候选/淘汰/异常)
- tracking(第7章)与 self_check 的链接结论由后续步骤回填;此处填可推导部分。
"""
import json, sys, os, glob, datetime, collections

def load_run(run_dir, run_id):
    files = {}
    for i in range(1, 7):
        p = os.path.join(run_dir, f"w{i}.json")
        if os.path.exists(p):
            files[i] = json.load(open(p))
        else:
            files[i] = None
    return files

def build_report(run_dir, run_id, domain, slug, domain_plan_path=None):
    files = load_run(run_dir, run_id)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    sections = []
    for sid in range(1, 7):
        w = files.get(sid)
        if w is None:
            # 缺板块 → 状态词三分:未验证(缺失)
            sections.append({
                "section_id": sid,
                "section_name": f"section-{sid}",
                "status": "empty",
                "empty_statement": {
                    "result": "not_verified",
                    "search_methods_tried": ["worker 未返回结果(见 audit)"],
                    "limits": "worker 未完成/文件缺失,需定向重试",
                },
                "entries": [],
            })
            continue
        sec = {
            "section_id": int(w.get("section_id", sid)),
            "section_name": w.get("section_name", f"section-{sid}"),
            "status": w.get("status", "ok"),
            "entries": w.get("entries", []),
        }
        if w.get("empty_statement"):
            sec["empty_statement"] = w["empty_statement"]
        if w.get("notes"):
            sec["notes"] = w["notes"]
        sections.append(sec)

    # 第 7 章 持续追踪清单:只收「可持续跟踪的源」(平台/人物/组织/项目/数据集/会议),
    # 排除一次性内容条目(kind=dynamic 产业动态、kind=article 资讯文章)——它们的追踪由母体源承担。
    tracking = []
    order = {"P0": 0, "P1": 1, "P2": 2}
    flag_projects = {"lerobot", "openpi", "isaac-gr00t", "isac-gr00t"}

    def prio_for(sid, kind, name):
        k = (kind or "").strip()
        nm = (name or "").lower()
        if k == "人物" or k == "person":
            return "P0"
        if k == "平台" or k == "platform":
            return "P0" if sid in (1, 2) else "P1"   # 论文/数据平台是核心入口
        if k == "数据集" or k == "dataset":
            return "P1"
        if k == "项目" or k == "project":
            return "P0" if any(f in nm for f in flag_projects) else "P1"
        if k == "组织" or k == "org":
            return "P0" if "ieee" in nm else "P1"
        if k == "会议/展会" or k == "conference":
            return "P0"   # 即将举办的旗舰会议,核心跟踪对象
        if k == "论文" or k == "paper":
            return "P2"   # 单篇论文经其平台追踪即可
        return "P1"

    for sid in range(1, 7):
        w = files.get(sid)
        if not w:
            continue
        for e in w.get("entries", []):
            kind = (e.get("kind") or "").strip()
            if kind in ("动态", "dynamic", "article"):
                continue   # 一次性内容条目,不进入持续追踪清单
            acc = e.get("access")
            if not acc or "track_url" not in acc:
                continue
            name = e.get("name")
            url = acc.get("track_url")
            ttype = acc.get("track_type", "manual")
            method = {
                "subscribable": "订阅(RSS/Newsletter)",
                "followable": "关注(Watch/社交)",
                "re-searchable": "定期检索(检索式)",
                "manual": "人工查看",
            }.get(ttype, "人工查看")
            prio = prio_for(sid, kind, name)
            rc = e.get("representative_content", [])
            if any(x.get("is_classic") for x in rc):
                prio = "P0"   # 经典/历史高价值源升 P0
            tracking.append({
                "source_name": name,
                "section_id": sid,
                "track_url": url,
                "track_method": method,
                "track_type": ttype,
                "priority": prio,
            })
    # P0 置顶,其次按板块;同优先级按板块 id
    tracking.sort(key=lambda t: (order.get(t["priority"], 9), t["section_id"]))
    # P0 短名单上限:超过 P0_LIMIT 的降级 P1,保证优先级列有区分度(宁精勿滥)
    P0_LIMIT = 12
    seen_p0 = 0
    for t in tracking:
        if t["priority"] == "P0":
            seen_p0 += 1
            if seen_p0 > P0_LIMIT:
                t["priority"] = "P1"
    tracking.sort(key=lambda t: (order.get(t["priority"], 9), t["section_id"]))

    # overview:尽量从领域拆解(domain-plan)取;缺失时给默认
    overview = {
        "definition": f"{domain} 的软硬件一体机器人与具身学习领域。",
        "sub_directions": [
            "机器人操作(Manipulation)", "导航与运动(Navigation & Locomotion)",
            "模仿学习与 VLA 模型", "仿真与 Sim2Real", "多模态感知与规划", "人形机器人(Humanoid)",
        ],
        "boundaries": {
            "includes": ["软硬件一体的机器人系统", "具身学习的软硬件栈"],
            "excludes": ["纯 CV/NLP 无具身载体", "纯机械结构设计(无学习)", "纯消费数码"],
        },
        "search_strategy": "中英双路检索;结构化 API 优先(OpenAlex/Crossref/GitHub API)+ 门户直抓;web_search 不可用(缺 key)时退化为 curl 直连,已记入 audit anomalies。时间窗:板块 3/4 近期近 3 个月、板块 6 动态近 6 个月,经典/历史高价值豁免但逐条标注。",
        "gate_decision": "明确领域直跑(gate=clear),无实质歧义。",
        "known_limits": [
            "本环境 web_search/web_fetch 缺 key,检索退化为 curl 直连,中文路覆盖受限",
            "HuggingFace 被环境阻断,HF 托管的数据集/权重/许可无法直验,已逐条标注",
            "Semantic Scholar 限速,部分论文元数据以 OpenAlex/Crossref 为准",
        ],
    }

    report = {
        "run_id": run_id,
        "generated_at": now,
        "domain": domain,
        "domain_slug": slug,
        "report_language": "zh",
        "weight": {"academic": 0.5, "industry": 0.5},
        "overview": overview,
        "sections": sections,
        "tracking": tracking,
        "self_check": {
            "link_total": 0, "link_pass": 0, "link_warn": 0, "link_fail": 0,
            "meta_checked": 0, "meta_fail": 0,
            "failures": [],
            "notes": "待自检后回填",
        },
    }
    return report

def build_audit(run_dir, run_id, domain, slug, now):
    files = load_run(run_dir, run_id)
    secs = []
    for sid in range(1, 7):
        w = files.get(sid)
        a = {}
        if w:
            aud = w.get("audit", {})
            a = {
                "section_id": sid,
                "status": "failed" if w is None else w.get("status", "ok"),
                "queries": aud.get("queries", []),
                "sources_used": aud.get("sources_used", []),
                "selected": [{"name": e.get("name"), "url": e.get("url"), "reason": e.get("reason", "")[:120]} for e in w.get("entries", [])],
                "rejected": [{"name": c.get("name"), "url": c.get("url"), "reason": c.get("reason", "")[:120]} for c in w.get("candidates_rejected", [])],
                "anomalies": aud.get("anomalies", []),
                "counts": aud.get("counts", {}),
            }
        else:
            a = {"section_id": sid, "status": "failed", "queries": [],
                 "selected": [], "rejected": [],
                 "anomalies": ["worker 文件缺失"], "counts": {}}
        secs.append(a)
    return {
        "run_id": run_id,
        "generated_at": now,
        "domain_name": domain,
        "domain_slug": slug,
        "plan": {
            "keywords": {"zh": ["具身智能", "机器人操作", "模仿学习", "视觉语言动作模型", "仿真到现实迁移", "人形机器人"],
                          "en": ["embodied AI", "robot manipulation", "imitation learning", "vision-language-action", "sim-to-real", "humanoid robot"]},
            "sub_directions": ["操作", "导航与运动", "模仿学习与VLA", "仿真与Sim2Real", "多模态感知", "人形机器人"],
            "boundaries": {"includes": ["软硬件一体机器人系统"], "excludes": ["纯CV/NLP无具身", "纯机械结构", "纯消费数码"]},
            "gate_decision": "clear",
        },
        "time_windows": {
            "window_3m": "2026-07-30,2026-10-30",
            "window_6m": "2026-04-30,2026-10-30",
            "classic_exempt": True,
        },
        "budget": {
            "per_worker": "见各板块 anomalies(独立预算/失败隔离/定向重试 记录)",
            "retries": ["首轮 6 worker 全部未落盘 → 重试运行(run 内二次)"],
        },
        "sections": secs,
        "self_check": {"actions": ["待自检后回填"]},
    }

if __name__ == "__main__":
    run_dir, run_id, domain, slug = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    report = build_report(run_dir, run_id, domain, slug)
    audit = build_audit(run_dir, run_id, domain, slug, now)
    out_dir = os.path.join(os.path.dirname(os.path.dirname(run_dir)), "source-maps")
    os.makedirs(out_dir, exist_ok=True)
    rp = os.path.join(out_dir, f"{slug}.json")
    ap = os.path.join(out_dir, f"{slug}.audit.json")
    json.dump(report, open(rp, "w"), ensure_ascii=False, indent=2)
    json.dump(audit, open(ap, "w"), ensure_ascii=False, indent=2)
    nsec = sum(1 for s in report["sections"] if s["status"] != "empty")
    nent = sum(len(s["entries"]) for s in report["sections"])
    print(json.dumps({"report": rp, "audit": ap, "sections_with_data": nsec, "total_entries": nent, "tracking_rows": len(report["tracking"])}, ensure_ascii=False))
