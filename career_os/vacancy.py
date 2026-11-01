from __future__ import annotations

import html
import http.client
import ipaddress
import re
import socket
import ssl
from html.parser import HTMLParser
from typing import Dict
from urllib.parse import urljoin, urlsplit


_MAX_RESPONSE_BYTES = 2 * 1024 * 1024
_MAX_REDIRECTS = 5
_MAX_URL_LENGTH = 2048
_REDIRECT_STATUSES = {301, 302, 303, 307, 308}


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
    text = html.unescape("".join(parser.parts))
    text = re.sub(r"[ \t\r\f\v]+", " ", text)
    text = re.sub(r"\n[ \t]*\n+", "\n\n", text)
    return text.strip()


def _resolve_public_addresses(host: str, port: int):
    try:
        records = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    except OSError as exc:
        raise ValueError("Vacancy host could not be resolved.") from exc

    addresses = []
    seen = set()
    for family, socktype, proto, _, sockaddr in records:
        try:
            address = ipaddress.ip_address(sockaddr[0].split("%", 1)[0])
        except ValueError as exc:
            raise ValueError("Vacancy host resolved to an invalid IP address.") from exc
        if not address.is_global:
            raise ValueError("Vacancy URL resolves to a non-public IP address.")
        key = (family, socktype, proto, sockaddr)
        if key not in seen:
            seen.add(key)
            addresses.append((family, socktype, proto, sockaddr))

    if not addresses:
        raise ValueError("Vacancy host has no usable public IP address.")
    return addresses


def _validated_target(url: str):
    if not isinstance(url, str) or not url or len(url) > _MAX_URL_LENGTH:
        raise ValueError("Invalid vacancy URL.")
    if any(ord(char) < 32 or ord(char) == 127 for char in url):
        raise ValueError("Invalid vacancy URL.")

    try:
        parsed = urlsplit(url)
        scheme = parsed.scheme.lower()
        host = parsed.hostname
        port = parsed.port
    except ValueError as exc:
        raise ValueError("Invalid vacancy URL.") from exc

    if scheme not in {"http", "https"} or not host:
        raise ValueError("Vacancy URL must use HTTP or HTTPS and include a host.")
    if parsed.username is not None or parsed.password is not None:
        raise ValueError("Vacancy URL must not contain embedded credentials.")
    if "%" in host or any(char.isspace() for char in host):
        raise ValueError("Invalid vacancy hostname.")

    expected_port = 443 if scheme == "https" else 80
    if port is not None and port != expected_port:
        raise ValueError("Vacancy URL must use the standard HTTP or HTTPS port.")
    port = expected_port
    path = parsed.path or "/"
    if parsed.query:
        path += "?" + parsed.query

    addresses = _resolve_public_addresses(host, port)
    return scheme, host, port, path, addresses


class _PinnedHTTPConnection(http.client.HTTPConnection):
    def __init__(self, host, port, timeout, address_info):
        super().__init__(host, port, timeout=timeout)
        self.address_info = address_info

    def connect(self):
        family, socktype, proto, sockaddr = self.address_info
        sock = socket.socket(family, socktype, proto)
        try:
            sock.settimeout(self.timeout)
            sock.connect(sockaddr)
        except Exception:
            sock.close()
            raise
        self.sock = sock


class _PinnedHTTPSConnection(http.client.HTTPSConnection):
    def __init__(self, host, port, timeout, address_info):
        super().__init__(host, port, timeout=timeout, context=ssl.create_default_context())
        self.address_info = address_info

    def connect(self):
        family, socktype, proto, sockaddr = self.address_info
        sock = socket.socket(family, socktype, proto)
        try:
            sock.settimeout(self.timeout)
            sock.connect(sockaddr)
            self.sock = self._context.wrap_socket(sock, server_hostname=self.host)
        except Exception:
            sock.close()
            raise


def _request_once(target, timeout: float):
    scheme, host, port, path, addresses = target
    last_error = None
    for address_info in addresses:
        connection_class = _PinnedHTTPSConnection if scheme == "https" else _PinnedHTTPConnection
        connection = connection_class(host, port, timeout, address_info)
        try:
            connection.request(
                "GET",
                path,
                headers={
                    "User-Agent": "CareerOS/5.1 (+repository execution layer)",
                    "Accept": "text/html,application/xhtml+xml,text/plain;q=0.9,*/*;q=0.1",
                    "Accept-Encoding": "identity",
                    "Connection": "close",
                },
            )
            response = connection.getresponse()
            if response.status in _REDIRECT_STATUSES:
                return response.status, response.getheader("Location"), b"", "utf-8"
            if response.status < 200 or response.status >= 300:
                raise ValueError(f"Vacancy server returned HTTP {response.status}.")
            raw = response.read(_MAX_RESPONSE_BYTES + 1)
            if len(raw) > _MAX_RESPONSE_BYTES:
                raise ValueError("Vacancy response exceeds the 2 MiB size limit.")
            charset = response.headers.get_content_charset() or "utf-8"
            return response.status, None, raw, charset
        except (OSError, http.client.HTTPException) as exc:
            last_error = exc
        finally:
            connection.close()

    raise ValueError("Could not connect to the public vacancy host.") from last_error


def fetch_url(url: str, timeout: int = 20) -> Dict[str, str]:
    if timeout <= 0:
        raise ValueError("Timeout must be greater than zero.")
    timeout = min(timeout, 30)
    current_url = url

    for redirect_count in range(_MAX_REDIRECTS + 1):
        target = _validated_target(current_url)
        status, location, raw, charset = _request_once(target, timeout)
        if status not in _REDIRECT_STATUSES and len(raw) > _MAX_RESPONSE_BYTES:
            raise ValueError("Vacancy response exceeds the 2 MiB size limit.")
        if status not in _REDIRECT_STATUSES:
            html_text = raw.decode(charset, errors="replace")
            return {
                "url": url,
                "final_url": current_url,
                "html": html_text,
                "text": html_to_text(html_text),
            }
        if redirect_count >= _MAX_REDIRECTS:
            raise ValueError("Vacancy URL exceeded the redirect limit.")
        if not location:
            raise ValueError("Vacancy server returned a redirect without a location.")
        current_url = urljoin(current_url, location)

    raise ValueError("Vacancy URL exceeded the redirect limit.")
