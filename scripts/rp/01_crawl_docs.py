"""Stage A: crawl design documents for 봉누도, 봉누도 2, 콩밥특별시 (D-047).

Sources
  namu  namu.moe (namu.wiki mirror; namu.wiki itself returns 403 to this host)
        seeds + every sub-page under the seed title, depth <= 3
  site  www.bongnudo.site (봉누도 2 official wiki), all sitemap URLs
  wwme  wwme.kr RP directory / channel list (streamer -> RP name -> role -> chzzk id)

Output: data/rp/raw/docs/{namu,site,wwme}/<slug>.html + .txt, and
        data/rp/raw/docs/manifest.csv (url, source, server, title, path, bytes, fetched_at)
Resumable: pages already on disk are skipped. 2 s between requests.
"""
import csv, hashlib, re, sys, time, urllib.parse
from datetime import datetime, timezone
from pathlib import Path

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/rp/raw/docs"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) Chrome/131 Safari/537.36 (course research crawler)"}
DELAY = 2.0

NAMU_SEEDS = {
    "bongnudo1": ["봉누도"],
    "bongnudo2": ["봉누도 2"],
    "kongbap": ["콩밥특별시", "콩콩/콩밥특별시"],
}
WWME = {
    "bongnudo1": ["bongnudo/channel"],
    "bongnudo2": ["bongnudo2/rp"],
    "kongbap": ["kongbapsi/rp"],
}

session = requests.Session()
session.headers.update(UA)


def slug(s):
    h = hashlib.sha1(s.encode()).hexdigest()[:8]
    s = re.sub(r"[^\w가-힣]+", "_", s).strip("_")[:80]
    return f"{s}_{h}"


def fetch(url):
    for i in range(3):
        try:
            r = session.get(url, timeout=30)
            if r.status_code == 200:
                if 'charset' not in r.headers.get('content-type', '').lower():
                    r.encoding = 'utf-8'  # wwme.kr sends no charset; requests would guess latin-1
                return r.text
            if r.status_code in (403, 404):
                print(f"  {r.status_code} {url}")
                return None
        except requests.RequestException as e:
            print("  err", e)
        time.sleep(5 * (i + 1))
    return None


def to_text(html):
    soup = BeautifulSoup(html, "html.parser")
    for t in soup(["script", "style", "noscript", "svg", "header", "nav", "footer"]):
        t.decompose()
    main = soup.find("article") or soup.find("main") or soup.body or soup
    txt = main.get_text("\n", strip=True)
    return re.sub(r"\n{2,}", "\n", txt)


def save(source, server, url, title, html, rows):
    d = OUT / source
    d.mkdir(parents=True, exist_ok=True)
    p = d / slug(title or url)
    p.with_suffix(".html").write_text(html)
    p.with_suffix(".txt").write_text(f"URL: {url}\nTITLE: {title}\n\n" + to_text(html))
    rows.append(dict(url=url, source=source, server=server, title=title,
                     path=str(p.relative_to(ROOT)) + ".txt", bytes=len(html),
                     fetched_at=datetime.now(timezone.utc).isoformat(timespec="seconds")))


def crawl_namu(rows, done):
    for server, seeds in NAMU_SEEDS.items():
        queue = [(s, 0) for s in seeds]
        seen = set()
        while queue:
            title, depth = queue.pop(0)
            if title in seen:
                continue
            seen.add(title)
            url = "https://namu.moe/w/" + urllib.parse.quote(title)
            if url in done:
                html = (OUT / "namu" / (slug(title) + ".html")).read_text()
            else:
                print(f"[namu:{server}] d{depth} {title}")
                html = fetch(url)
                time.sleep(DELAY)
                if not html:
                    continue
                save("namu", server, url, title, html, rows)
            if depth >= 3:
                continue
            for href in re.findall(r"href=['\"]/w/([^'\"#?]+)", html):
                t = urllib.parse.unquote(href)
                if any(t.startswith(s + "/") for s in seeds) and t not in seen:
                    queue.append((t, depth + 1))


def crawl_site(rows, done):
    sm = fetch("https://www.bongnudo.site/sitemap.xml") or ""
    urls = re.findall(r"<loc>([^<]+)</loc>", sm)
    for url in urls:
        if url in done:
            continue
        print(f"[site] {url}")
        html = fetch(url)
        time.sleep(DELAY)
        if html:
            path = urllib.parse.urlparse(url).path.strip("/") or "home"
            save("site", "bongnudo2", url, "site/" + path, html, rows)


def crawl_wwme(rows, done):
    for server, paths in WWME.items():
        for p in paths:
            url = "https://wwme.kr/" + p
            if url in done:
                continue
            print(f"[wwme] {url}")
            html = fetch(url)
            time.sleep(DELAY)
            if html:
                save("wwme", server, url, "wwme/" + p, html, rows)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    man = OUT / "manifest.csv"
    old = list(csv.DictReader(man.open())) if man.exists() else []
    done = {r["url"] for r in old}
    rows = []
    which = sys.argv[1:] or ["namu", "site", "wwme"]
    try:
        if "namu" in which: crawl_namu(rows, done)
        if "site" in which: crawl_site(rows, done)
        if "wwme" in which: crawl_wwme(rows, done)
    finally:
        allrows = old + rows
        if allrows:
            with man.open("w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(allrows[0]))
                w.writeheader(); w.writerows(allrows)
        print(f"new pages: {len(rows)}, total: {len(allrows)}")


if __name__ == "__main__":
    main()
