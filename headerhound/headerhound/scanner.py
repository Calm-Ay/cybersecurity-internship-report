from __future__ import annotations

from http.cookies import SimpleCookie
from typing import Any
from urllib.parse import urlparse

import requests

SECURITY_HEADERS = {
    "content-security-policy": "Missing Content-Security-Policy",
    "strict-transport-security": "Missing Strict-Transport-Security",
    "x-frame-options": "Missing X-Frame-Options",
    "x-content-type-options": "Missing X-Content-Type-Options",
    "referrer-policy": "Missing Referrer-Policy",
    "permissions-policy": "Missing Permissions-Policy",
}


def normalize_url(url: str) -> str:
    url = url.strip()
    if not url:
        return url
    if not url.startswith(("http://", "https://")):
        return f"https://{url}"
    return url


def parse_set_cookie_headers(response: requests.Response) -> list[str]:
    raw = []
    header_obj = getattr(response.raw, "headers", None)
    if header_obj and hasattr(header_obj, "get_all"):
        raw = header_obj.get_all("Set-Cookie") or []
    if raw:
        return raw

    fallback = response.headers.get("Set-Cookie")
    return [fallback] if fallback else []


def analyze_cookies(set_cookie_headers: list[str]) -> list[dict[str, Any]]:
    results = []
    for header in set_cookie_headers:
        cookie = SimpleCookie()
        try:
            cookie.load(header)
        except Exception:
            continue

        for morsel in cookie.values():
            attrs = {k.lower(): v for k, v in morsel.items() if v}
            findings = []
            if "secure" not in attrs:
                findings.append("Missing Secure")
            if "httponly" not in attrs:
                findings.append("Missing HttpOnly")
            if "samesite" not in attrs:
                findings.append("Missing SameSite")

            results.append(
                {
                    "name": morsel.key,
                    "attributes": attrs,
                    "findings": findings,
                }
            )
    return results


def analyze_headers(response: requests.Response, origin: str | None = None) -> list[str]:
    headers = {k.lower(): v for k, v in response.headers.items()}
    findings = []

    for header, message in SECURITY_HEADERS.items():
        if header not in headers:
            findings.append(message)

    server = headers.get("server")
    powered_by = headers.get("x-powered-by")
    if server:
        findings.append(f"Server header exposed: {server}")
    if powered_by:
        findings.append(f"X-Powered-By exposed: {powered_by}")

    aco = headers.get("access-control-allow-origin")
    acc = headers.get("access-control-allow-credentials")
    if aco == "*":
        findings.append("CORS allows any origin (*)")
    if origin and aco and aco == origin:
        findings.append("CORS reflects supplied Origin header")
    if aco == "*" and acc and acc.lower() == "true":
        findings.append("Suspicious CORS: wildcard origin with credentials=true")

    return findings


def build_redirect_chain(response: requests.Response) -> list[dict[str, Any]]:
    chain = []
    for item in response.history:
        chain.append({
            "url": item.url,
            "status_code": item.status_code,
            "location": item.headers.get("Location"),
        })
    chain.append({"url": response.url, "status_code": response.status_code, "location": None})
    return chain


def scan_url(url: str, timeout: int = 10, origin: str = "https://evil.example") -> dict[str, Any]:
    normalized = normalize_url(url)
    parsed = urlparse(normalized)
    result: dict[str, Any] = {
        "input": url,
        "url": normalized,
        "host": parsed.netloc,
        "status": "ok",
    }

    try:
        response = requests.get(
            normalized,
            timeout=timeout,
            allow_redirects=True,
            headers={
                "User-Agent": "HeaderHound/0.1",
                "Origin": origin,
            },
        )
        set_cookie_headers = parse_set_cookie_headers(response)
        cookies = analyze_cookies(set_cookie_headers)
        findings = analyze_headers(response, origin=origin)

        for cookie in cookies:
            for finding in cookie["findings"]:
                findings.append(f"Cookie {cookie['name']}: {finding}")

        result.update(
            {
                "final_url": response.url,
                "status_code": response.status_code,
                "headers": dict(response.headers),
                "redirect_chain": build_redirect_chain(response),
                "cookies": cookies,
                "findings": findings,
            }
        )
    except requests.RequestException as exc:
        result.update({"status": "error", "error": str(exc), "findings": []})

    return result
