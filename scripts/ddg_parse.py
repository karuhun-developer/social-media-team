#!/usr/bin/env python3
"""ddg_parse.py — parse HTML DuckDuckGo lite dari stdin -> JSON.
Ambil judul + URL hasil organik, decode redirect uddg=. Stdlib saja.
"""
import sys, re, json, html
from urllib.parse import unquote, urlparse, parse_qs

RAW = sys.stdin.read()

def decode_ddg(href):
    # link lite biasanya //duckduckgo.com/l/?uddg=<encoded>
    if 'uddg=' in href:
        try:
            q = parse_qs(urlparse(href if href.startswith('http') else 'https:' + href).query)
            if 'uddg' in q:
                return unquote(q['uddg'][0])
        except Exception:
            pass
    if href.startswith('//'):
        return 'https:' + href
    return href

items = []
seen = set()
# hasil lite: <a rel="nofollow" href="...">judul</a> di kelas result-link
for m in re.finditer(r'<a[^>]+class="result-link"[^>]*href="([^"]+)"[^>]*>(.*?)</a>',
                     RAW, re.DOTALL | re.IGNORECASE):
    href, title = m.group(1), m.group(2)
    url = decode_ddg(html.unescape(href))
    title = re.sub(r'<[^>]+>', '', html.unescape(title)).strip()
    if not url.startswith('http') or url in seen or not title:
        continue
    seen.add(url)
    items.append({
        "title": title, "url": url, "source_type": "duckduckgo",
        "topic": "news", "summary": "", "meta": {},
    })

# fallback: kalau class berubah, tangkap semua anchor uddg=
if not items:
    for m in re.finditer(r'href="([^"]*uddg=[^"]+)"[^>]*>(.*?)</a>', RAW, re.DOTALL):
        href, title = m.group(1), m.group(2)
        url = decode_ddg(html.unescape(href))
        title = re.sub(r'<[^>]+>', '', html.unescape(title)).strip()
        if not url.startswith('http') or url in seen or not title:
            continue
        seen.add(url)
        items.append({"title": title, "url": url, "source_type": "duckduckgo",
                      "topic": "news", "summary": "", "meta": {}})

json.dump({"source_type": "duckduckgo", "count": len(items), "items": items[:20]},
          sys.stdout, ensure_ascii=False, indent=2)
