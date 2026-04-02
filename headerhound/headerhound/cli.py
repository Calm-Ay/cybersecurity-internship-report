from __future__ import annotations

import argparse
from pathlib import Path

from .output import format_json, format_text
from .scanner import scan_url


def load_targets(url: str | None, file_path: str | None) -> list[str]:
    targets = []
    if url:
        targets.append(url)
    if file_path:
        for line in Path(file_path).read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                targets.append(line)
    seen = set()
    deduped = []
    for target in targets:
        if target not in seen:
            seen.add(target)
            deduped.append(target)
    return deduped


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="HeaderHound - web header misconfiguration scanner")
    parser.add_argument("--url", help="Single URL to scan")
    parser.add_argument("--file", help="File containing URLs to scan")
    parser.add_argument("--timeout", type=int, default=10, help="Request timeout in seconds")
    parser.add_argument("--format", choices=["text", "json"], default="text", help="Output format")
    parser.add_argument("--output", help="Write results to file")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if not args.url and not args.file:
        parser.error("provide --url or --file")

    targets = load_targets(args.url, args.file)
    results = [scan_url(target, timeout=args.timeout) for target in targets]

    rendered = format_json(results) if args.format == "json" else format_text(results)

    if args.output:
        Path(args.output).write_text(rendered)
    else:
        print(rendered)

    return 0
