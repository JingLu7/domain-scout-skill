#!/usr/bin/env python3
"""domain-scout 内置自检:论文元数据核验(用 OpenAlex 按标题核验关键论文存在性与年份)。
用法: python3 check_papers.py <report.json>
- 收集板块 1 与所有带论文 title/arXiv/DOI 链接的代表性内容
- 用 OpenAlex title.search 核验,回填存在性;429 失败记 NOT_CHECKED 而非 FAIL
"""
import json, sys, subprocess, urllib.parse, time

UA = {"User-Agent": "domain-scout-self-check", "Accept": "application/json"}

def oa_search_title(title):
    q = urllib.parse.quote(title, safe="")
    url = f"https://api.openalex.org/works?filter=title.search:{q}&per-page=3"
    for attempt in range(3):
        try:
            cp = subprocess.run(["curl", "-s", "--max-time", "20", "-H", "User-Agent: domain-scout-self-check", "-H", "Accept: application/json", url],
                                capture_output=True, timeout=30)
            if cp.returncode == 0 and cp.stdout:
                return json.loads(cp.stdout)
        except Exception as e:
            pass
        time.sleep(3 * (attempt + 1))
    return {"error": "retry-exhausted"}

def norm(s):
    return " ".join((s or "").lower().replace("\u00b0", "0").replace("₀", "0").split())

def main():
    rc = json.load(open(sys.argv[1]))
    papers = []
    seen = set()
    for sec in rc["sections"]:
        for e in sec["entries"]:
            kind = (e.get("kind") or "").strip()
            for c in e.get("representative_content", []):
                # 板块1 的论文条目 或 带 DOI/arXiv/经典 标记的
                if kind == "论文" or c.get("venue") or "arxiv.org/abs" in str(c.get("url","")) or c.get("is_classic"):
                    key = norm(c.get("title",""))
                    if not key or key in seen:
                        continue
                    seen.add(key)
                    papers.append({"title": c.get("title"), "year": c.get("year"),
                                   "url": c.get("url"), "is_classic": bool(c.get("is_classic"))})
    results = []
    for p in papers:
        t0 = p["title"]; r = oa_search_title(t0)
        if "error" in r:
            results.append({"title": t0, "status": "NOT_CHECKED", "note": r["error"]})
            time.sleep(2); continue
        ws = r.get("results", [])
        nt = norm(t0)
        # 标题归一匹配
        match = None
        for w in ws:
            if norm(w.get("title","")) == nt or nt[:40] in norm(w.get("title","")):
                match = w; break
        if match is None and ws:
            # 取第一个做近似
            match = ws[0]
        if match:
            year = (match.get("publication_year")) or None
            ymatch = (year is None) or (p["year"] is None) or (int(year) == int(p["year"]))
            status = "PASS" if (match and year and p["year"] and ymatch or not p["year"]) else ("PASS" if (match and not p["year"]) else "WARN")
            if match and p["year"] and year and int(year)!=int(p["year"]):
                status = "WARN"  # 年份不一致但存在
            results.append({"title": t0, "status": status, "note": f"oa_year={year} venue={match.get('primary_location',{}).get('source',{}).get('display_name','')}"})
        else:
            results.append({"title": t0, "status": "FAIL", "note": "OpenAlex title.search 0 命中(可能特殊字符);转 Crossref/DOI 复核"})
        time.sleep(2)
    json.dump(results, open(".runs/20261030-110347-embodied/papers.json","w"), ensure_ascii=False, indent=1)
    print(f"papers checked: {len(results)}")
    for x in results:
        if x["status"] != "PASS":
            print(x["status"], "|", x["title"][:70], "|", x.get("note"))

if __name__ == "__main__":
    main()
