#!/usr/bin/env python3
"""rss_parse.py — baca RSS/Atom (mungkin banyak feed di-concat) dari stdin -> JSON.
Pakai stdlib saja. Tahan banting: ekstrak blok <item>/<entry> via regex, parse per-blok.
"""
import sys, re, json, html
import xml.etree.ElementTree as ET

RAW = sys.stdin.read()

def strip_ns(tag):
    return tag.split('}', 1)[-1] if '}' in tag else tag

def text_of(el, *names):
    for child in el.iter():
        if strip_ns(child.tag) in names:
            if child.text and child.text.strip():
                return child.text.strip()
            # Atom <link href="...">
            href = child.attrib.get('href')
            if href:
                return href.strip()
    return None

def clean(s):
    if not s:
        return s
    s = html.unescape(s)
    s = re.sub(r'<[^>]+>', '', s)          # buang tag HTML di description
    s = re.sub(r'\s+', ' ', s).strip()
    return s[:300]

def link_of(el):
    # RSS: <link>text</link>; Atom: <link href=...>
    for child in el.iter():
        if strip_ns(child.tag) == 'link':
            if child.text and child.text.strip():
                return child.text.strip()
            href = child.attrib.get('href')
            rel = child.attrib.get('rel', 'alternate')
            if href and rel in ('alternate', ''):
                return href.strip()
    return None

items = []
seen = set()
# tangkap <item>...</item> (RSS) dan <entry>...</entry> (Atom)
for m in re.finditer(r'<(item|entry)\b.*?</\1>', RAW, re.DOTALL | re.IGNORECASE):
    block = m.group(0)
    try:
        el = ET.fromstring(block)
    except ET.ParseError:
        continue
    title = text_of(el, 'title')
    link = link_of(el)
    if not title or not link or link in seen:
        continue
    seen.add(link)
    desc = clean(text_of(el, 'description', 'summary', 'content'))
    pub = text_of(el, 'pubDate', 'published', 'updated')
    items.append({
        "title": clean(title),
        "url": link,
        "source_type": "rss",
        "topic": "news",
        "summary": desc or "",
        "meta": {"published": pub},
    })

json.dump({"source_type": "rss", "count": len(items), "items": items},
          sys.stdout, ensure_ascii=False, indent=2)
