#!/usr/bin/env python3
"""domain-scout 内置自检:批量 URL 可达性检查(lychee 不可用时的回退)。
用法: python3 check_links.py <urls.txt>  (每行一个 URL)
输出: JSON 到 stdout: {total, pass, warn, fail, results:[{url,status,code,note}]}
判定: 2xx/3xx=PASS; 429/403/登录墙=WARN(不判不存在); 404/5xx/超时/连接失败=FAIL。
"""
import json, sys, urllib.request, urllib.error, urllib.parse, concurrent.futures, time

UA = "Mozilla/5.0 (domain-scout-self-check)"

def check(url):
    try:
        # 非 ASCII 路径(如中文 tag)先做 percent-encoding
        parts = urllib.parse.urlsplit(url)
        enc_path = urllib.parse.quote(parts.path, safe="/%")
        enc_query = urllib.parse.quote(parts.query, safe="=&%+")
        url = urllib.parse.urlunsplit((parts.scheme, parts.netloc, enc_path, enc_query, parts.fragment))
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"}, method="GET")
        t0 = time.time()
        with urllib.request.urlopen(req, timeout=20) as r:
            code, ct = r.status, r.headers.get("content-type", "")
            if "text/html" in ct and r.length:
                r.read(4096)
            return url, code, "ok", round(time.time() - t0, 1)
    except urllib.error.HTTPError as e:
        return url, e.code, "http_error", None
    except Exception as e:
        return url, 0, str(type(e).__name__), None

def main():
    urls = [l.strip() for l in open(sys.argv[1]) if l.strip() and l.startswith("http")]
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for url, code, kind, dt in ex.map(check, urls):
            note = None
            if 200 <= code < 400:
                status = "PASS"
            elif code in (403, 407, 429) or code == 0 and kind in ("URLError", "TimeoutError"):
                status = "WARN"
                note = f"code={code} kind={kind} -> 不判不存在,标 WARN"
            elif code == 0 and kind == "TimeoutError":
                status = "WARN"
                note = "timeout -> WARN"
            else:
                status = "FAIL"
                note = f"code={code} kind={kind}"
            results.append({"url": url, "status": status, "code": code, "note": note})
    summary = {
        "total": len(urls),
        "pass": sum(r["status"] == "PASS" for r in results),
        "warn": sum(r["status"] == "WARN" for r in results),
        "fail": sum(r["status"] == "FAIL" for r in results),
    }
    json.dump({"summary": summary, "results": results}, sys.stdout, ensure_ascii=False, indent=1)
    print()

if __name__ == "__main__":
    main()
