from __future__ import annotations

import json
from typing import Any


def format_text(results: list[dict[str, Any]]) -> str:
    blocks = []
    for result in results:
        lines = [
            f"Target: {result.get('url')}",
            f"Status: {result.get('status')}",
        ]

        if result.get("status") == "error":
            lines.append(f"Error: {result.get('error')}")
            blocks.append("\n".join(lines))
            continue

        lines.extend(
            [
                f"Final URL: {result.get('final_url')}",
                f"HTTP Status: {result.get('status_code')}",
                "Findings:",
            ]
        )

        findings = result.get("findings") or []
        if findings:
            lines.extend([f"  - {finding}" for finding in findings])
        else:
            lines.append("  - No obvious issues found by current checks")

        lines.append("Redirect Chain:")
        for item in result.get("redirect_chain", []):
            location = f" -> {item['location']}" if item.get("location") else ""
            lines.append(f"  - {item['status_code']} {item['url']}{location}")

        blocks.append("\n".join(lines))

    return "\n\n".join(blocks)


def format_json(results: list[dict[str, Any]]) -> str:
    return json.dumps(results, indent=2)
