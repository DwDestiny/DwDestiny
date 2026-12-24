#!/usr/bin/env python3
"""Generate light and dark GitHub profile telemetry SVGs from public GitHub data.

Zero external dependencies (Python 3 stdlib only).
Uses GITHUB_TOKEN when available; only reads public repositories and public
contributions so private activity is never leaked into the profile README.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

USERNAME = os.environ.get("PROFILE_USERNAME", "DwDestiny")
OUT_DIR = Path(os.environ.get("TELEMETRY_OUT_DIR", "assets/generated"))

THEMES = {
    "light": {
        "bg": "#FAFAFA",
        "surface": "#FFFFFF",
        "subtle": "#F3F3F1",
        "ink": "#161618",
        "secondary": "#525258",
        "muted": "#84848B",
        "rule": "#E4E4E2",
        "rule_strong": "#C8C8C4",
        "accent": "#D9480F",
        "pass": "#1B7F52",
        "ramp": ["#EEEEEC", "#D5D5D2", "#9D9DA2", "#47474D", "#D9480F"],
        "lang_palette": ["#161618", "#525258", "#84848B", "#D9480F", "#B5B5B0", "#D6D6D2"],
    },
    "dark": {
        "bg": "#0B0B0B",
        "surface": "#121214",
        "subtle": "#18181B",
        "ink": "#ECECEF",
        "secondary": "#A1A1AA",
        "muted": "#6C6C75",
        "rule": "#222226",
        "rule_strong": "#383840",
        "accent": "#FF6B35",
        "pass": "#4FD18B",
        "ramp": ["#18181B", "#2C2C32", "#52525B", "#B4B4BC", "#FF6B35"],
        "lang_palette": ["#ECECEF", "#A1A1AA", "#6C6C75", "#FF6B35", "#484852", "#32323A"],
    },
}


def http_json(url: str, *, method: str = "GET", body: dict[str, Any] | None = None) -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-telemetry",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_public_profile_stats(username: str) -> dict[str, Any]:
    user = http_json(f"https://api.github.com/users/{username}")
    created_year = int(user.get("created_at", "2018-01-01")[:4])

    repos: list[dict[str, Any]] = []
    page = 1
    while page <= 5:
        chunk = http_json(
            f"https://api.github.com/users/{username}/repos?type=owner&per_page=100&page={page}"
        )
        if not chunk:
            break
        repos.extend(chunk)
        if len(chunk) < 100:
            break
        page += 1

    # Exclude forks and private repos strictly so metrics represent original public work.
    source_repos = [
        r for r in repos if not r.get("private") and not r.get("fork")
    ]
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in source_repos)
    total_forks = sum(int(r.get("forks_count", 0)) for r in source_repos)

    lang_bytes: dict[str, int] = {}
    for r in source_repos:
        lang_url = r.get("languages_url")
        if not lang_url:
            continue
        try:
            langs = http_json(lang_url)
        except urllib.error.URLError:
            continue
        for k, v in langs.items():
            # Keep language mix focused on actual software code; ignore tiny Dockerfile counts
            if k in {"Dockerfile"} and int(v) < 5000:
                continue
            lang_bytes[k] = lang_bytes.get(k, 0) + int(v)

    sorted_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)
    top_langs = sorted_langs[:5]
    other_bytes = sum(v for _, v in sorted_langs[5:])
    if other_bytes > 0:
        top_langs.append(("Other", other_bytes))
    lang_total = sum(v for _, v in top_langs) or 1

    # Public contributions heatmap (always matches anonymous visitor view strictly,
    # even when GITHUB_TOKEN is supplied for REST API rate-limit headroom).
    weeks: list[list[tuple[str, int]]] = []
    public_total = 0
    active_days = 0
    use_graphql_contribs = os.environ.get("USE_GRAPHQL_CONTRIBS") == "1" and bool(
        os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    )
    if use_graphql_contribs:
        query = """
        query($login: String!) {
          user(login: $login) {
            contributionsCollection {
              contributionCalendar {
                totalContributions
                weeks {
                  contributionDays {
                    date
                    contributionCount
                    contributionLevel
                  }
                }
              }
            }
          }
        }
        """
        gql = http_json(
            "https://api.github.com/graphql",
            method="POST",
            body={"query": query, "variables": {"login": username}},
        )
        cal = (
            gql.get("data", {})
            .get("user", {})
            .get("contributionsCollection", {})
            .get("contributionCalendar", {})
        )
        # Note: in GitHub Actions with GITHUB_TOKEN (or when restricted view applies),
        # only public contributions are included. Compute exact count from calendar days.
        level_map = {
            "NONE": 0,
            "FIRST_QUARTILE": 1,
            "SECOND_QUARTILE": 2,
            "THIRD_QUARTILE": 3,
            "FOURTH_QUARTILE": 4,
        }
        for w in cal.get("weeks", []):
            col: list[tuple[str, int]] = []
            for d in w.get("contributionDays", []):
                cnt = int(d.get("contributionCount", 0))
                lvl = level_map.get(d.get("contributionLevel", "NONE"), 0)
                if cnt > 0:
                    active_days += 1
                public_total += cnt
                col.append((d.get("date", ""), lvl))
            weeks.append(col)
    else:
        # Unauthenticated fallback: parse public HTML contribution calendar SVG/table
        import re

        req = urllib.request.Request(
            f"https://github.com/users/{username}/contributions",
            headers={"User-Agent": f"{username}-profile-telemetry"},
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            page_html = resp.read().decode("utf-8", errors="ignore")
        m_total = re.search(r"([\d,]+)\s+contributions?\s+in the last year", page_html, re.I)
        if m_total:
            public_total = int(m_total.group(1).replace(",", ""))
        cells = re.findall(r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*data-level="(\d)"', page_html)
        cells.sort(key=lambda x: x[0])
        by_date = [(d, int(l)) for d, l in cells]
        active_days = sum(1 for _, l in by_date if l > 0)
        for i in range(0, len(by_date), 7):
            weeks.append(by_date[i : i + 7])

    # Keep only the most recent 52 weeks for crisp grid alignment
    weeks = weeks[-52:]

    # Keep existing tags if a release lookup fails
    def latest_tag(repo: str, fallback: str) -> str:
        try:
            rel = http_json(f"https://api.github.com/repos/{username}/{repo}/releases/latest")
            tag = str(rel.get("tag_name") or "").strip()
            return tag if tag else fallback
        except urllib.error.URLError:
            return fallback

    release_tags = {
        "agent-factory": latest_tag("agent-factory", ""),
        "yonty-bot": latest_tag("yonty-bot", ""),
    }

    return {
        "username": username,
        "created_year": created_year,
        "followers": int(user.get("followers", 0)),
        "source_repos": len(source_repos),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "public_contributions": public_total,
        "active_days": active_days,
        "weeks": weeks,
        "release_tags": release_tags,
        "languages": [
            {"name": name, "bytes": b, "pct": b * 100.0 / lang_total}
            for name, b in top_langs
        ],
        "updated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC"),
    }


def render_svg(stats: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    w, h = 1200, 424
    pad = 52
    inner_w = w - pad * 2
    sans = "-apple-system, BlinkMacSystemFont, 'Inter', 'Segoe UI', 'PingFang SC', sans-serif"
    mono = "ui-monospace, 'SF Mono', 'JetBrains Mono', Menlo, monospace"

    # Heatmap geometry: 52 columns x 7 rows
    cell = 15
    gap = 4
    grid_w = 52 * cell + 51 * gap  # 984 px
    grid_x = (w - grid_w) // 2
    grid_y = 196

    rect_els: list[str] = []
    # Build month labels from first day of each week column (no legend collision!)
    month_labels: list[tuple[int, int, str]] = []
    last_month = ""
    for ci, col in enumerate(stats["weeks"]):
        x = grid_x + ci * (cell + gap)
        if col and col[0][0]:
            try:
                d_obj = dt.date.fromisoformat(col[0][0])
                m_str = d_obj.strftime("%b").upper()
                if m_str != last_month and (ci == 0 or ci > 1):
                    if not month_labels or ci >= month_labels[-1][0] + 3:
                        month_labels.append((ci, x, m_str))
                        last_month = m_str
            except ValueError:
                pass
        for ri, (_, lvl) in enumerate(col[:7]):
            y = grid_y + ri * (cell + gap)
            color = t["ramp"][max(0, min(4, lvl))]
            rect_els.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2.5" fill="{color}"/>'
            )

    # Stacked language distribution bar
    bar_x = pad
    bar_y = 358
    bar_w = inner_w
    bar_h = 10
    cur_x = float(bar_x)
    bar_els: list[str] = []
    legend_els: list[str] = []
    lx = float(bar_x)
    for i, lang in enumerate(stats["languages"]):
        seg_w = max(4.0, (lang["pct"] / 100.0) * bar_w)
        if i == len(stats["languages"]) - 1:
            seg_w = (bar_x + bar_w) - cur_x
        color = t["lang_palette"][i % len(t["lang_palette"])]
        bar_els.append(
            f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{max(0.0, seg_w - 2.0):.1f}" '
            f'height="{bar_h}" rx="2" fill="{color}"/>'
        )
        cur_x += seg_w
        pct_txt = f"{lang['pct']:.1f}%"
        label = html.escape(lang["name"])
        legend_els.append(
            f'<rect x="{lx:.1f}" y="{bar_y + 22}" width="8" height="8" rx="1.5" fill="{color}"/>'
            f'<text x="{lx + 14:.1f}" y="{bar_y + 30}" font-family="{mono}" font-size="13" '
            f'fill="{t["ink"]}" font-weight="600">{label}</text>'
            f'<text x="{lx + 14 + len(label) * 8.2 + 8:.1f}" y="{bar_y + 30}" '
            f'font-family="{mono}" font-size="13" fill="{t["muted"]}">{pct_txt}</text>'
        )
        lx += 14 + len(label) * 8.2 + len(pct_txt) * 8.2 + 34

    # Metric strip (4 balanced readouts)
    metrics = [
        ("PUBLIC CONTRIBUTIONS", f"{stats['public_contributions']:,}", "last 12 months", t["accent"]),
        ("ORIGINAL STARS", f"{stats['total_stars']:,}", f"{stats['source_repos']} public repos", t["ink"]),
        ("PUBLIC FORKS", f"{stats['total_forks']:,}", "community forks", t["ink"]),
        ("ACTIVE DAYS", f"{stats['active_days']:,}", f"member since {stats['created_year']}", t["pass"]),
    ]
    metric_els: list[str] = []
    col_w = inner_w / 4.0
    for idx, (lbl, val, sub, val_color) in enumerate(metrics):
        mx = pad + idx * col_w
        if idx > 0:
            metric_els.append(
                f'<line x1="{mx - 18:.1f}" y1="68" x2="{mx - 18:.1f}" y2="132" stroke="{t["rule"]}" stroke-width="1"/>'
            )
        metric_els.append(
            f'<text x="{mx:.1f}" y="82" font-family="{mono}" font-size="12" letter-spacing="1.4" fill="{t["muted"]}">{lbl}</text>'
            f'<text x="{mx:.1f}" y="117" font-family="{sans}" font-size="36" font-weight="700" letter-spacing="-1.2" fill="{val_color}">{val}</text>'
            f'<text x="{mx:.1f}" y="137" font-family="{mono}" font-size="12.5" fill="{t["secondary"]}">{sub}</text>'
        )

    clean_months = [
        f'<text x="{x}" y="{grid_y - 9}" font-family="{mono}" font-size="11" '
        f'letter-spacing="1.1" fill="{t["muted"]}">{m_str}</text>'
        for _, x, m_str in month_labels
    ]

    # Put matrix label + LESS/MORE legend on their own dedicated row well above month labels
    legend_y = 166
    legend_rx = grid_x + grid_w
    ramp_els = [
        f'<text x="{grid_x}" y="{legend_y}" font-family="{mono}" font-size="11" letter-spacing="1.3" fill="{t["muted"]}">52-WEEK PUBLIC ACTIVITY</text>',
        f'<text x="{legend_rx - 122}" y="{legend_y}" font-family="{mono}" font-size="10.5" letter-spacing="0.8" fill="{t["muted"]}" text-anchor="end">LESS</text>',
    ]
    for ri, rc in enumerate(t["ramp"]):
        ramp_els.append(
            f'<rect x="{legend_rx - 112 + ri * 16}" y="{legend_y - 9}" width="11" height="11" rx="2" fill="{rc}"/>'
        )
    ramp_els.append(
        f'<text x="{legend_rx - 22}" y="{legend_y}" font-family="{mono}" font-size="10.5" letter-spacing="0.8" fill="{t["muted"]}">MORE</text>'
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t-title t-desc">
  <title id="t-title">DwDestiny Public Telemetry &amp; Contribution Activity</title>
  <desc id="t-desc">{stats['public_contributions']:,} public contributions in the last year, {stats['total_stars']} stars across {stats['source_repos']} public source repositories, and language distribution by repository bytes.</desc>

  <rect width="{w}" height="{h}" rx="14" fill="{t['bg']}" stroke="{t['rule']}" stroke-width="1"/>

  <!-- Corner registration crop marks -->
  <g stroke="{t['rule_strong']}" stroke-width="1.2" fill="none">
    <path d="M18 32 V18 H32"/>
    <path d="M{w-32} 18 H{w-18} V32"/>
    <path d="M18 {h-32} V{h-18} H32"/>
    <path d="M{w-32} {h-18} H{w-18} V{h-32}"/>
  </g>

  <!-- Header strip -->
  <circle cx="{pad + 4}" cy="36" r="3.5" fill="{t['pass']}"/>
  <text x="{pad + 16}" y="40" font-family="{mono}" font-size="12.5" font-weight="600" letter-spacing="1.8" fill="{t['ink']}">PLATE 03 · LIVE PUBLIC TELEMETRY</text>
  <text x="{w - pad}" y="40" font-family="{mono}" font-size="12" letter-spacing="1.1" fill="{t['muted']}" text-anchor="end">UPDATED {stats['updated_utc']} · AUTO-SYNCED</text>
  <line x1="{pad}" y1="54" x2="{w - pad}" y2="54" stroke="{t['rule']}" stroke-width="1"/>

  <!-- Metric strip -->
  <g id="metrics">
    {''.join(metric_els)}
  </g>

  <!-- Contribution Heatmap -->
  <g id="heatmap">
    {''.join(clean_months)}
    {''.join(ramp_els)}
    {''.join(rect_els)}
  </g>

  <!-- Public Language Distribution -->
  <line x1="{pad}" y1="343" x2="{w - pad}" y2="343" stroke="{t['rule']}" stroke-width="1"/>
  <g id="languages">
    {''.join(bar_els)}
    {''.join(legend_els)}
    <text x="{w - pad}" y="{bar_y + 30}" font-family="{mono}" font-size="11.5" letter-spacing="1" fill="{t['muted']}" text-anchor="end">PUBLIC REPO BYTES</text>
  </g>
</svg>
"""


def update_ecosystem_versions(release_tags: dict[str, str]) -> None:
    """Keep release version labels inside PLATE 01 ecosystem SVGs fresh."""
    import re

    eco_dir = Path(os.environ.get("ECOSYSTEM_DIR", "assets/readme"))
    for theme in ("light", "dark"):
        svg_path = eco_dir / f"ecosystem-{theme}.svg"
        if not svg_path.exists():
            continue
        content = svg_path.read_text(encoding="utf-8")
        updated = content
        for repo, tag in release_tags.items():
            if not tag:
                continue
            safe_tag = html.escape(tag)
            pattern = rf'(<text[^>]*id="ver-{re.escape(repo)}"[^>]*>)[^<]*(</text>)'
            updated = re.sub(pattern, rf"\g<1>{safe_tag}\g<2>", updated, count=1)
        if updated != content:
            svg_path.write_text(updated, encoding="utf-8")
            print(f"updated versions in {svg_path}")


def main() -> int:
    stats = fetch_public_profile_stats(USERNAME)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for theme in ("light", "dark"):
        svg = render_svg(stats, theme)
        out = OUT_DIR / f"telemetry-{theme}.svg"
        out.write_text(svg, encoding="utf-8")
        print(f"wrote {out} ({len(svg)} bytes)")
    update_ecosystem_versions(stats.get("release_tags", {}))
    print(json.dumps({k: v for k, v in stats.items() if k != "weeks"}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
