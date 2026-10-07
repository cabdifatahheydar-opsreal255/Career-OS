from __future__ import annotations

import html
import re
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict

class _VisibleTextParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts = []
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "noscript"}:
            self._skip += 1
        if tag in {"p", "div", "li", "br", "h1", "h2", "h3", "h4", "tr"} and not self._skip:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in {"script", "style", "noscript"} and self._skip:
            self._skip -= 1
        if tag in {"p", "div", "li", "h1", "h2", "h3", "h4", "tr"} and not self._skip:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self._skip:
            self.parts.append(data)

def html_to_text(raw_html: str) -> str:
    parser = _VisibleTextParser()
    parser.feed(raw_html)
    text = html.unescape(" ".join(parser.parts))
    text = re.sub(r"[ \t\r\f\v]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n\n", text)
    return text.strip()

def fetch_url(url: str, timeout: int = 20) -> Dict[str, str]:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "CareerOS/5.1 (+repository execution layer)"},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        raw = response.read()
        content_type = response.headers.get_content_charset() or "utf-8"
        html_text = raw.decode(content_type, errors="replace")
        final_url = response.geturl()
    return {
        "url": url,
        "final_url": final_url,
        "html": html_text,
        "text": html_to_text(html_text),
    }
