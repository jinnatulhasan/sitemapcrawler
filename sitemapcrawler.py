import requests
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from urllib.parse import urljoin
from dateutil import parser   # robust ISO8601 parser

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
}

COMMON_SITEMAPS = [
    "sitemap.xml",
    "sitemap_index.xml",
    "sitemap1.xml",
    "sitemap-news.xml"
]

def get_sitemaps_from_robots(website):
    robots_url = urljoin(website, "/robots.txt")
    try:
        response = requests.get(robots_url, headers=HEADERS, timeout=10)
        response.raise_for_status()
    except Exception:
        return [urljoin(website, p) for p in COMMON_SITEMAPS]
    
    sitemaps = []
    for line in response.text.splitlines():
        if line.lower().startswith("sitemap:"):
            sitemap_url = line.split(":", 1)[1].strip()
            sitemaps.append(sitemap_url)

    if not sitemaps:
        sitemaps = [urljoin(website, p) for p in COMMON_SITEMAPS]
    return sitemaps

def strip_ns(tag):
    return tag.split("}")[-1] if "}" in tag else tag

def parse_sitemap(sitemap_url, seen=None):
    if seen is None:
        seen = set()
    if sitemap_url in seen:
        return []
    seen.add(sitemap_url)

    urls = []
    try:
        response = requests.get(sitemap_url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        root = ET.fromstring(response.content)
    except Exception:
        return []

    for child in root:
        tag = strip_ns(child.tag)

        if tag == "sitemap":  # sitemap index
            loc = child.find(".//{*}loc")
            if loc is not None:
                urls.extend(parse_sitemap(loc.text, seen=seen))

        elif tag == "url":
            loc = child.find(".//{*}loc")
            lastmod = child.find(".//{*}lastmod")
            if loc is not None:
                urls.append((loc.text, lastmod.text if lastmod is not None else None))

    return urls

def filter_recent_urls(urls, hours=24):
    cutoff = datetime.now(timezone.utc) - timedelta(hours=hours)
    recent = []
    for loc, lastmod in urls:
        if lastmod:
            try:
                lm_time = parser.isoparse(lastmod)
                if lm_time > cutoff:
                    recent.append(loc)
            except Exception:
                pass
    return recent

if __name__ == "__main__":
    websites = [
        "https://www.buzzbingo.com"
    ]

    for site in websites:
        sitemaps = get_sitemaps_from_robots(site)
        for sm in sitemaps:
            urls = parse_sitemap(sm)
            recent = filter_recent_urls(urls, hours=24)
            for u in recent:
                print(u)