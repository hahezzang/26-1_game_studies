"""Build the streamer -> RP role roster from crawled wwme.kr pages (D-047).

Input : data/rp/raw/docs/wwme/*.html (from 01_crawl_docs.py)
Output: data/rp/processed/roster.csv
        server, streamer, chzzk_id, followers, rp_name, group, role_raw, role_class

role_class is a keyword rule (ROLE_RULES, first match wins). It is a sampling frame for Stage C,
not a finding; ambiguous rows fall to "citizen".
"""
import csv, re
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
IN = ROOT / "data/rp/raw/docs"
OUT = ROOT / "data/rp/processed/roster.csv"

ROLE_RULES = [  # (class, regex over "group role")
    ("staff", r"가이드|운영|시장|시청|주최"),
    ("police", r"경찰|청장|경위|경감|경정|경사|경장|순경|LSPD|특공"),
    ("ems", r"EMS|병원|간호|의사|중증외상|구급|의료"),
    ("press", r"기자|언론|방송국|보도|NEWS|뉴스"),
    ("transit", r"교정|교통정비|정비|택시|견인"),
    ("crime", r"갱|두목|조직|마피아|카르텔|범죄|조폭|히트맨|암살|용병|밀수|세탁|위스퍼|판도라"),
    ("business", r"사장|직원|매니저|점장|식당|카페|클럽|버거|레스토랑|튜닝|사업|알바|파트타임|배달|메이드|요리"),
    ("citizen", r"."),
]


GROUP_TYPES = list(csv.DictReader((ROOT / "research/rp_servers/group_types.csv").open()))


def role_class(text, server=None):
    """Group list from namu '집단 및 세력' pages first (group_types.csv), keyword rules second."""
    for g in GROUP_TYPES:
        if g["server"] == server and re.search(g["group_pattern"], text or "", re.I):
            return g["type"]
    for cls, rx in ROLE_RULES:
        if re.search(rx, text or ""):
            return cls
    return "citizen"


def cid(href):
    m = re.search(r"chzzk\.naver\.com/(?:live/)?([0-9a-f]{32})", href)
    return m.group(1) if m else ""


def parse_rp_page(html, server):
    """wwme /<server>/rp : card -> h3 streamer link, buttons 'RP | group | role'."""
    rows = []
    s = BeautifulSoup(html, "html.parser")
    for c in s.find_all("div", class_=re.compile(r"rounded-lg border bg-card")):
        a = c.find("a", href=re.compile("chzzk.naver.com"))
        if not a:
            continue
        for b in c.find_all("button"):
            t = b.get_text(" | ", strip=True)
            if "추가" in t or "등록된 RP" in t:
                continue
            parts = [p.strip() for p in t.split(" | ")]
            rp, group, role = (parts + ["", "", ""])[:3]
            # bongnudo2 format: 'RP | group · role'
            if "·" in group and not role:
                group, role = [x.strip() for x in group.split("·", 1)]
            rows.append(dict(server=server, streamer=a.get_text(strip=True), chzzk_id=cid(a["href"]),
                             followers="", rp_name=rp, group=group, role_raw=role,
                             role_class=role_class(f"{group} {role}", server)))
    return rows


def parse_channel_page(html, server):
    """wwme /bongnudo/channel : the full list sits in an embedded JS object
    {channelId, channelName, ..., followerCount, ..., players:[{rpName, job, jobTitle}]}."""
    rows = []
    for m in re.finditer(r'\{channelId:"([0-9a-f]{32})",channelName:"([^"]*)".*?followerCount:(\d+).*?'
                         r'players:\[(.*?)\]\}', html):
        ch, name, fol, players = m.groups()
        ps = re.findall(r'rpName:"([^"]*)",job:"([^"]*)",jobTitle:"([^"]*)"', players) or [("", "", "")]
        for rp, job, title in ps:
            rows.append(dict(server=server, streamer=name, chzzk_id=ch, followers=fol, rp_name=rp,
                             group=job, role_raw=title, role_class=role_class(f"{job} {title}", server)))
    if rows:
        return rows
    s = BeautifulSoup(html, "html.parser")
    for a in s.find_all("a", href=re.compile(r"chzzk\.naver\.com/live/")):
        h2 = a.find("h2")
        if not h2:
            continue
        f = a.find("span", class_=re.compile("font-semibold"))
        card = a.parent
        infos = card.find_all("div", class_=re.compile(r"rounded-sm border p-2"))
        if not infos:
            infos = [None]
        for d in infos:
            rp = group = role = ""
            if d is not None:
                rp = d.find("span", class_=re.compile("font-bold")).get_text(strip=True)
                spans = [x.get_text(strip=True) for x in d.find_all("span", class_=re.compile("text-gray-500"))]
                group, role = (spans + ["", ""])[:2]
                if len(spans) == 1:
                    group, role = "", spans[0]
            rows.append(dict(server=server, streamer=h2.get_text(strip=True), chzzk_id=cid(a["href"]),
                             followers=f.get_text(strip=True).replace(",", "") if f else "",
                             rp_name=rp, group=group, role_raw=role,
                             role_class=role_class(f"{group} {role}", server)))
    return rows


def main():
    import importlib.util
    spec = importlib.util.spec_from_file_location("crawl", Path(__file__).with_name("01_crawl_docs.py"))
    crawl = importlib.util.module_from_spec(spec); spec.loader.exec_module(crawl)
    rows = []
    for server, paths in crawl.WWME.items():
        for p in paths:
            f = IN / "wwme" / (crawl.slug("wwme/" + p) + ".html")
            if not f.exists():
                print("missing", f); continue
            html = f.read_text()
            rows += (parse_channel_page if p.endswith("/channel") else parse_rp_page)(html, server)
    # wwme cards on the 봉누도2 page also carry RPs from earlier servers (e.g. '콩밥특별시 경찰',
    # '봉누도경찰서' = season-1 police). They are kept but flagged keep=False.
    EXCL = {"bongnudo2": r"콩밥특별시|봉누도경찰서$"}
    for r in rows:
        r["keep"] = not (r["server"] in EXCL and re.search(EXCL[r["server"]], r["group"] or ""))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    from collections import Counter
    for srv in sorted({r["server"] for r in rows}):
        sub = [r for r in rows if r["server"] == srv and r["keep"]]
        print(srv, len(sub), "rows,", len({r["chzzk_id"] for r in sub}), "channels",
              dict(Counter(r["role_class"] for r in sub)))


if __name__ == "__main__":
    main()
