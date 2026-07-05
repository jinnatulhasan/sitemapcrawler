# Sitemap Crawler

A small Python script that finds recently updated pages on any website by crawling its sitemap - useful for tracking your own publishing cadence, or keeping an eye on what a competitor just changed.

Built by [Whizz People](https://whizzpeople.com), a digital agency doing SEO, web development, and AI automation.

## What it does

Point it at a website and it will:

1. Read `robots.txt` to discover the site's sitemap URL(s), falling back to common paths (`sitemap.xml`, `sitemap_index.xml`, etc.) if none are listed.
2. Recursively parse sitemap indexes and individual sitemaps, following nested sitemaps as needed.
3. Collect every URL along with its `lastmod` timestamp.
4. Filter down to only the URLs modified within a given time window (default: the last 24 hours).

No API keys, no third-party SEO tool subscription - just `robots.txt` and public sitemap XML, which every reasonably well-built site already exposes.

## Why

Sitemaps already tell you when a page last changed. Most people never look. This surfaces that signal directly, which is handy for:

- Checking whether your own site is actually publishing/updating on the cadence you think it is.
- Spotting when a competitor refreshes a page, without manually re-checking it.
- Quick content-freshness audits before a technical SEO review.

## Requirements

- Python 3.8+
- `requests`
- `python-dateutil`

## Install

```bash
git clone https://github.com/jinnatulhasan/sitemapcrawler.git
cd sitemapcrawler
pip install -r requirements.txt
```

## Usage

Edit the `websites` list at the bottom of `sitemapcrawler.py` with the site(s) you want to check, then run:

```bash
python sitemapcrawler.py
```

```python
if __name__ == "__main__":
    websites = [
        "https://example.com"
    ]
    ...
```

It prints the URL of every page on that site modified within the last 24 hours. To change the window, adjust the `hours` argument passed to `filter_recent_urls()`.

## How it works under the hood

- `get_sitemaps_from_robots()` - parses `robots.txt` for `Sitemap:` directives, with a fallback list of common sitemap paths if the site doesn't declare one.
- `parse_sitemap()` - recursively walks sitemap index files (`<sitemapindex>`) down to individual `<urlset>` entries, returning `(url, lastmod)` pairs.
- `filter_recent_urls()` - keeps only entries whose `lastmod` falls within the requested time window.

## License

MIT - see [LICENSE](LICENSE).
