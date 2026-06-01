#!/usr/bin/env python3
"""Extract readable text from a WeChat public account article."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import urllib.request
from pathlib import Path


UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125 Safari/537.36"
)


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = resp.read()
        charset = resp.headers.get_content_charset() or "utf-8"
    return data.decode(charset, errors="replace")


def first_match(pattern: str, text: str) -> str:
    match = re.search(pattern, text)
    return html.unescape(match.group(1)).strip() if match else ""


def clean_html(fragment: str) -> str:
    fragment = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", " ", fragment)
    fragment = re.sub(r"<br\s*/?>", "\n", fragment)
    fragment = re.sub(r"</p>|</section>|</div>|</h[1-6]>", "\n", fragment)
    fragment = re.sub(r"<[^>]+>", " ", fragment)
    text = html.unescape(fragment)
    text = re.sub(r"[\t\r\f\v ]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n", text)
    lines = [line.strip() for line in text.splitlines()]
    return "\n".join(line for line in lines if line)


def extract(html_text: str, url: str) -> dict:
    title = first_match(r'<meta property="og:title" content="([^"]*)"', html_text)
    if not title:
        title = first_match(r"var msg_title = '([^']*)'", html_text)

    author = first_match(r"var nickname = \"([^\"]*)\"", html_text)
    if not author:
        author = first_match(r"var nickname = '([^']*)'", html_text)

    content_match = re.search(
        r'<div[^>]+id="js_content"[\s\S]*?</div>\s*</div>\s*</div>',
        html_text,
    )
    content_html = content_match.group(0) if content_match else html_text
    text = clean_html(content_html)

    return {
        "url": url,
        "title": title,
        "author": author,
        "text": text,
        "char_count": len(text),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--output", "-o", help="Write JSON to this path")
    args = parser.parse_args()

    article = extract(fetch(args.url), args.url)
    payload = json.dumps(article, ensure_ascii=False, indent=2)

    if args.output:
        path = Path(args.output)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)

    if not article["text"] or len(article["text"]) < 200:
        print("warning: extracted text is short; the page may be blocked", file=sys.stderr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

