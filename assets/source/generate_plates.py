#!/usr/bin/env python3
"""Render bespoke dual-theme visual plates for DwDestiny GitHub profile README.

Outputs:
  - assets/readme/hero-light.webp / hero-dark.webp       (English hero, 2400x780)
  - assets/readme/hero-zh-light.webp / hero-zh-dark.webp (Chinese hero, 2400x780)
  - assets/readme/artifacts-light.webp / artifacts-dark.webp (2x2 real proof wall, 2400x1420)
  - assets/readme/ecosystem-light.svg / ecosystem-dark.svg   (Pure vector SVG map, 1200x440)
"""

from __future__ import annotations

import base64
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw

import os

REPO_ROOT = Path(__file__).resolve().parents[2]
TMP = Path(os.environ.get("PROFILE_TMP", str(REPO_ROOT / "_tmp")))
OUT_README = REPO_ROOT / "assets" / "readme"
OUT_SOURCE = REPO_ROOT / "assets" / "source"
CHROME = "/usr/bin/google-chrome"


def b64_img(path: Path) -> str:
    ext = path.suffix.lower().lstrip(".")
    mime = {"png": "image/png", "webp": "image/webp", "jpg": "image/jpeg", "jpeg": "image/jpeg"}[ext]
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{data}"


def make_codex_specimen(theme: str) -> Path:
    """Compose a crisp 16:9 checkerboard transparency specimen from real repo outputs."""
    cw, ch = 1120, 560
    if theme == "light":
        c1, c2 = (242, 242, 239), (229, 229, 225)
        frame_bg = (250, 250, 250)
        chip_bg = (22, 22, 24)
        chip_fg = (250, 250, 250)
        rule = (212, 212, 208)
    else:
        c1, c2 = (24, 24, 28), (33, 33, 39)
        frame_bg = (18, 18, 20)
        chip_bg = (236, 236, 239)
        chip_fg = (18, 18, 20)
        rule = (56, 56, 64)

    canvas = Image.new("RGB", (cw, ch), frame_bg)
    draw = ImageDraw.Draw(canvas)
    tile = 22
    for y in range(0, ch, tile):
        for x in range(0, cw, tile):
            col = c1 if ((x // tile) + (y // tile)) % 2 == 0 else c2
            draw.rectangle([x, y, x + tile, y + tile], fill=col)

    # Paste real transparent PNG cutouts cleanly
    av = Image.open(TMP / "proof" / "codex-avatar.png").convert("RGBA")
    av_h = 492
    av_w = int(av.width * (av_h / av.height))
    av_rs = av.resize((av_w, av_h), Image.Resampling.LANCZOS)
    canvas.paste(av_rs, (124, 34), av_rs)

    wt = Image.open(TMP / "proof" / "watercolor-tablet.png").convert("RGBA")
    wt_h = 456
    wt_w = int(wt.width * (wt_h / wt.height))
    wt_rs = wt.resize((wt_w, wt_h), Image.Resampling.LANCZOS)
    canvas.paste(wt_rs, (356, 56), wt_rs)

    # Right side: real sprite-sheet contact strip card (4 frames, crisp vector-drawn label via HTML overlay later)
    sheet = Image.open(TMP / "proof" / "sprite-sheet.png").convert("RGB")
    strip_w, strip_h = 432, 184
    strip_x, strip_y = 636, 134
    draw.rounded_rectangle([strip_x - 10, strip_y - 14, strip_x + strip_w + 10, strip_y + strip_h + 10], radius=12, fill=frame_bg, outline=rule, width=2)
    fw = sheet.width // 11
    for idx, src_i in enumerate([0, 3, 6, 9]):
        crop = sheet.crop((src_i * fw, 0, (src_i + 1) * fw, sheet.height)).resize((98, 122), Image.Resampling.LANCZOS)
        fx = strip_x + 10 + idx * 104
        canvas.paste(crop, (fx, strip_y + 42))
        draw.rectangle([fx, strip_y + 42, fx + 98, strip_y + 164], outline=rule, width=1)
    # Crisp pill bar filled with TTF font (no tiny bitmap text)
    from PIL import ImageFont
    try:
        font_mono = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 14)
    except OSError:
        font_mono = ImageFont.load_default()
    draw.rounded_rectangle([strip_x + 10, strip_y + 4, strip_x + 186, strip_y + 30], radius=5, fill=chip_bg)
    draw.text((strip_x + 22, strip_y + 9), "ATLAS · 11 FRAMES", fill=chip_fg, font=font_mono)
    # Mai running bichon frame preview at bottom right
    mai = Image.open(TMP / "proof" / "mai-running.gif").convert("RGBA").resize((126, 136), Image.Resampling.LANCZOS)
    canvas.paste(mai, (790, 376), mai)

    out = TMP / f"codex-specimen-{theme}.png"
    canvas.save(out, optimize=True)
    return out


def render_html_to_webp(html_path: Path, webp_path: Path, width: int, height: int) -> None:
    png_path = TMP / (webp_path.stem + ".png")
    cmd = [
        CHROME,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--hide-scrollbars",
        "--force-device-scale-factor=2",
        f"--window-size={width},{height}",
        f"--screenshot={png_path}",
        html_path.as_uri(),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    im = Image.open(png_path).convert("RGB")
    im.save(webp_path, "WEBP", quality=92, method=6)
    print(f"rendered {webp_path.name}: {im.size}, {webp_path.stat().st_size // 1024} KB")


def build_hero_html(theme: str, lang: str) -> str:
    is_dark = theme == "dark"
    bg = "#0B0B0B" if is_dark else "#FAFAFA"
    ink = "#ECECEF" if is_dark else "#161618"
    sec = "#A1A1AA" if is_dark else "#525258"
    muted = "#6C6C75" if is_dark else "#84848B"
    rule = "#222226" if is_dark else "#E4E4E2"
    rule_s = "#383840" if is_dark else "#C8C8C4"
    accent = "#FF6B35" if is_dark else "#D9480F"
    pass_c = "#4FD18B" if is_dark else "#1B7F52"
    paper = "#F5F5F2"
    ring = "#3A3A44" if is_dark else "#CBCBC7"
    tick = "#52525E" if is_dark else "#B5B5B0"

    avatar_src = b64_img(TMP / "avatar-paper-1024.png")

    if lang == "en":
        eyebrow = "AI PRODUCT BUILDER · INDEPENDENT DEVELOPER"
        h1_line1 = "I build systems that"
        h1_line2 = 'let AI agents ship<span class="dot">.</span>'
        sub = "Multi-agent factories, ChatOps dev teams, reusable skill pipelines, and native macOS tools — engineered to hold up outside the demo."
        stations = ["01 FACTORY", "02 CHATOPS", "03 SKILLS", "04 APPS"]
        status = "SHIPPING OPEN SOURCE &amp; INDIE AI TOOLS"
        meta_l = "PYTHON · SHELL · SWIFT · TYPESCRIPT · EST. 2018"
        meta_r = "PLATE 00 · DWDESTINY PROFILE"
        fig_cap = "FIG. 01 · LINEWORK PORTRAIT"
        h1_size = "56px"
        h1_track = "-0.036em"
        sub_size = "18px"
    else:
        eyebrow = "AI 产品经理 · 独立开发者 · 北京"
        h1_line1 = "把 AI Agent 做成"
        h1_line2 = '真正能交付的系统<span class="dot">。</span>'
        sub = "多智能体软件工厂、群聊协作研发团队、可复用 Skill 产线与原生 macOS 工具——只做脱离演示依然跑得稳的工程。"
        stations = ["01 软件工厂", "02 群聊研发", "03 SKILL 产线", "04 原生产品"]
        status = "持续维护开源与独立产品"
        meta_l = "PYTHON · SHELL · SWIFT · TYPESCRIPT · EST. 2018"
        meta_r = "PLATE 00 · DWDESTINY 主页"
        fig_cap = "FIG. 01 · 线条肖像"
        h1_size = "52px"
        h1_track = "-0.012em"
        sub_size = "18.5px"

    # Build 60 precision horological ticks around the portrait medallion
    ticks_svg = []
    cx, cy, r_in, r_out_sm, r_out_lg = 160, 160, 134, 140, 146
    import math
    for i in range(60):
        ang = math.radians(i * 6 - 90)
        is_major = (i % 5 == 0)
        r_out = r_out_lg if is_major else r_out_sm
        sw = 1.6 if is_major else 0.9
        x1 = cx + r_in * math.cos(ang)
        y1 = cy + r_in * math.sin(ang)
        x2 = cx + r_out * math.cos(ang)
        y2 = cy + r_out * math.sin(ang)
        ticks_svg.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{tick}" stroke-width="{sw}"/>')

    # Orbital accent beacon dot at 38 deg
    bang = math.radians(-42)
    bx = cx + 150 * math.cos(bang)
    by = cy + 150 * math.sin(bang)

    station_html = "".join(
        f'<span class="st {"active" if i == 0 else ""}"><span class="dm"></span>{s}</span>'
        for i, s in enumerate(stations)
    )

    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1200px; height: 390px; overflow: hidden;
    background: {bg}; color: {ink};
    font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
    -webkit-font-smoothing: antialiased;
  }}
  .plate {{
    position: relative; width: 1200px; height: 390px;
    border: 1px solid {rule}; border-radius: 14px;
    background: {bg};
    padding: 0 54px;
    display: flex; flex-direction: column; justify-content: space-between;
  }}
  /* Corner crop marks */
  .crop {{ position: absolute; width: 14px; height: 14px; border-color: {rule_s}; border-style: solid; }}
  .crop.tl {{ top: 14px; left: 14px; border-width: 1.5px 0 0 1.5px; }}
  .crop.tr {{ top: 14px; right: 14px; border-width: 1.5px 1.5px 0 0; }}
  .crop.bl {{ bottom: 14px; left: 14px; border-width: 0 0 1.5px 1.5px; }}
  .crop.br {{ bottom: 14px; right: 14px; border-width: 0 1.5px 1.5px 0; }}

  .mono {{ font-family: ui-monospace, "SF Mono", "JetBrains Mono", Menlo, monospace; }}

  .topbar {{
    height: 52px; border-bottom: 1px solid {rule};
    display: flex; align-items: center; justify-content: space-between;
    font-size: 11.5px; letter-spacing: 0.14em; color: {muted};
  }}
  .brand {{ display: flex; align-items: center; gap: 10px; color: {ink}; font-weight: 700; }}
  .brand-box {{
    width: 22px; height: 22px; border: 1.4px solid {ink}; border-radius: 4px;
    display: flex; align-items: center; justify-content: center;
    font-size: 11px; letter-spacing: 0; color: {ink};
  }}
  .brand-box b {{ color: {accent}; font-weight: 700; margin-left: 1px; }}
  .brand-sep {{ color: {rule_s}; font-weight: 400; }}
  .brand-handle {{ color: {muted}; font-weight: 500; }}
  .status {{ display: flex; align-items: center; gap: 8px; color: {sec}; }}
  .live-dot {{ width: 7px; height: 7px; border-radius: 50%; background: {pass_c}; }}

  .main {{
    flex: 1; display: grid; grid-template-columns: 1.52fr 1fr; align-items: center; gap: 24px;
  }}
  .eyebrow {{
    display: flex; align-items: center; gap: 9px;
    font-size: 11.5px; letter-spacing: 0.16em; color: {sec}; font-weight: 600;
    margin-bottom: 16px;
  }}
  .sig-dot {{ width: 7px; height: 7px; border-radius: 50%; background: {accent}; }}
  h1 {{
    font-size: {h1_size}; line-height: 1.06; letter-spacing: {h1_track}; font-weight: 780;
    color: {ink}; margin-bottom: 16px;
  }}
  h1 .dot {{ color: {accent}; }}
  .sub {{
    font-size: {sub_size}; line-height: 1.48; color: {sec}; max-width: 600px;
    font-weight: 420; margin-bottom: 24px;
  }}
  .stations {{
    position: relative; display: flex; align-items: center; gap: 28px;
    padding-top: 14px; border-top: 1px solid {rule}; max-width: 540px;
  }}
  .st {{
    position: relative; font-family: ui-monospace, "SF Mono", Menlo, monospace;
    font-size: 11px; letter-spacing: 0.10em; color: {muted}; font-weight: 600;
    display: inline-flex; align-items: center; gap: 7px;
  }}
  .st.active {{ color: {accent}; }}
  .dm {{
    width: 6px; height: 6px; transform: rotate(45deg);
    background: {ink}; display: inline-block;
  }}
  .st.active .dm {{ background: {accent}; }}

  /* Portrait Medallion (generous clearance from top/bottom rules & caption) */
  .right {{
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    padding: 8px 0 4px;
  }}
  .medallion-wrap {{ position: relative; width: 226px; height: 226px; display: flex; align-items: center; justify-content: center; }}
  .dial {{ position: absolute; inset: 0; width: 226px; height: 226px; }}
  .portrait-circle {{
    width: 170px; height: 170px; border-radius: 50%; overflow: hidden;
    background: {paper}; border: 1.5px solid {ring};
    box-shadow: {"0 0 0 5px #121214" if is_dark else "0 0 0 5px #FFFFFF"};
    display: flex; align-items: center; justify-content: center;
  }}
  .portrait-circle img {{
    width: 100%; height: 100%; object-fit: cover; object-position: center 20%;
    transform: scale(1.03);
  }}
  .fig-cap {{
    margin-top: 12px; font-size: 10.5px; letter-spacing: 0.16em; color: {muted};
  }}

  .botbar {{
    height: 44px; border-top: 1px solid {rule};
    display: flex; align-items: center; justify-content: space-between;
    font-size: 11px; letter-spacing: 0.13em; color: {muted};
  }}
</style>
</head>
<body>
  <div class="plate">
    <div class="crop tl"></div><div class="crop tr"></div><div class="crop bl"></div><div class="crop br"></div>

    <div class="topbar mono">
      <div class="brand">
        <span class="brand-box">D<b>✦</b></span>
        <span>DANG</span>
        <span class="brand-sep">·</span>
        <span class="brand-handle">@DWDESTINY</span>
      </div>
      <div class="status"><span class="live-dot"></span><span>{status}</span></div>
    </div>

    <div class="main">
      <div>
        <div class="eyebrow mono"><span class="sig-dot"></span><span>{eyebrow}</span></div>
        <h1>{h1_line1}<br>{h1_line2}</h1>
        <p class="sub">{sub}</p>
        <div class="stations">{station_html}</div>
      </div>

      <div class="right">
        <div class="medallion-wrap">
          <svg class="dial" viewBox="0 0 320 320" fill="none" xmlns="http://www.w3.org/2000/svg">
            <circle cx="160" cy="160" r="150" stroke="{rule}" stroke-width="1"/>
            <circle cx="160" cy="160" r="130" stroke="{ring}" stroke-width="0.9" stroke-dasharray="2 4"/>
            {''.join(ticks_svg)}
            <!-- Cardinal registration notches -->
            <line x1="160" y1="0" x2="160" y2="10" stroke="{ink}" stroke-width="1.5"/>
            <line x1="160" y1="310" x2="160" y2="320" stroke="{ink}" stroke-width="1.5"/>
            <line x1="0" y1="160" x2="10" y2="160" stroke="{ink}" stroke-width="1.5"/>
            <line x1="310" y1="160" x2="320" y2="160" stroke="{ink}" stroke-width="1.5"/>
            <!-- Orbital signal dot -->
            <circle cx="{bx:.1f}" cy="{by:.1f}" r="5" fill="{accent}"/>
            <!-- Four-point drafting star echoing portrait hair star -->
            <path d="M52 72 L55 81 L64 84 L55 87 L52 96 L49 87 L40 84 L49 81 Z" fill="{accent}"/>
            <path d="M268 232 L270 238 L276 240 L270 242 L268 248 L266 242 L260 240 L266 238 Z" fill="{ink}" opacity="0.55"/>
          </svg>
          <div class="portrait-circle">
            <img src="{avatar_src}" alt="Dang line-art portrait">
          </div>
        </div>
        <div class="fig-cap mono">{fig_cap}</div>
      </div>
    </div>

    <div class="botbar mono">
      <span>{meta_l}</span>
      <span>{meta_r}</span>
    </div>
  </div>
</body>
</html>
"""


def build_artifacts_html(theme: str) -> str:
    is_dark = theme == "dark"
    bg = "#0B0B0B" if is_dark else "#FAFAFA"
    card_bg = "#121214" if is_dark else "#FFFFFF"
    ink = "#ECECEF" if is_dark else "#161618"
    sec = "#A1A1AA" if is_dark else "#525258"
    muted = "#6C6C75" if is_dark else "#84848B"
    rule = "#222226" if is_dark else "#E4E4E2"
    rule_s = "#383840" if is_dark else "#C8C8C4"
    accent = "#FF6B35" if is_dark else "#D9480F"

    af_img = b64_img(TMP / (f"ref-af-dark.webp" if is_dark else "ref-af-light.webp"))
    yonty_img = b64_img(TMP / "ref-yonty-hero.webp")
    layered_img = b64_img(TMP / "proof" / "layered-reveal.webp")
    codex_img = b64_img(TMP / f"codex-specimen-{theme}.png")

    cards = [
        ("01", "agent-factory", "Multi-worktree software factory · QA & incremental CI", "MIT · FACTORY", af_img, "#0B0B0B" if is_dark else "#FAFAFA", "contain"),
        ("02", "yonty-bot", "ChatOps coding team · service-enforced verify gates", "MIT · CHATOPS", yonty_img, "#F5E9D6", "contain"),
        ("03", "my_skill", "design-techniques plugin · layered ink-reveal specimen", "MIT · SKILLS", layered_img, "#0B0D10", "contain"),
        ("04", "codex-visual-asset-skills", "Transparent PNG · sprite atlas · Mai pet preview", "MIT · SPRITE PIPELINE", codex_img, "#18181C" if is_dark else "#EFEFEC", "cover"),
    ]

    cards_html = "".join(
        f"""<div class="card">
          <div class="thumb" style="background:{tbg}"><img src="{src}" alt="{name}" style="object-fit:{fit}"></div>
          <div class="cap">
            <div class="cap-l">
              <span class="num mono">{num}</span>
              <span class="name">{name}</span>
            </div>
            <span class="tag mono">{tag}</span>
          </div>
          <div class="desc">{desc}</div>
        </div>"""
        for num, name, desc, tag, src, tbg, fit in cards
    )

    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1200px; height: 778px; overflow: hidden;
    background: {bg}; color: {ink};
    font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", "PingFang SC", sans-serif;
    -webkit-font-smoothing: antialiased;
  }}
  .mono {{ font-family: ui-monospace, "SF Mono", "JetBrains Mono", Menlo, monospace; }}
  .plate {{
    position: relative; width: 1200px; height: 778px;
    border: 1px solid {rule}; border-radius: 14px;
    background: {bg}; padding: 0 50px;
    display: flex; flex-direction: column;
  }}
  .crop {{ position: absolute; width: 14px; height: 14px; border-color: {rule_s}; border-style: solid; }}
  .crop.tl {{ top: 14px; left: 14px; border-width: 1.5px 0 0 1.5px; }}
  .crop.tr {{ top: 14px; right: 14px; border-width: 1.5px 1.5px 0 0; }}
  .crop.bl {{ bottom: 14px; left: 14px; border-width: 0 0 1.5px 1.5px; }}
  .crop.br {{ bottom: 14px; right: 14px; border-width: 0 1.5px 1.5px 0; }}
  .topbar {{
    height: 54px; border-bottom: 1px solid {rule};
    display: flex; align-items: center; justify-content: space-between;
    font-size: 12px; letter-spacing: 0.14em; color: {muted};
  }}
  .topbar-l {{ display: flex; align-items: center; gap: 10px; color: {ink}; font-weight: 700; }}
  .dot {{ width: 7px; height: 7px; border-radius: 50%; background: {accent}; }}
  .grid {{
    flex: 1; padding: 24px 0 28px;
    display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr;
    gap: 22px;
  }}
  .card {{
    background: {card_bg}; border: 1px solid {rule}; border-radius: 10px;
    overflow: hidden; display: flex; flex-direction: column;
  }}
  .thumb {{
    height: 262px; overflow: hidden; border-bottom: 1px solid {rule};
    display: flex; align-items: center; justify-content: center;
  }}
  .thumb img {{ width: 100%; height: 100%; display: block; }}
  .cap {{
    padding: 12px 16px 3px;
    display: flex; align-items: baseline; justify-content: space-between; gap: 8px;
  }}
  .cap-l {{ display: flex; align-items: baseline; gap: 9px; }}
  .num {{ font-size: 11.5px; font-weight: 700; color: {accent}; letter-spacing: 0.08em; }}
  .name {{ font-size: 16px; font-weight: 700; color: {ink}; letter-spacing: -0.015em; }}
  .tag {{ font-size: 10.5px; color: {muted}; letter-spacing: 0.09em; white-space: nowrap; }}
  .desc {{ padding: 0 16px 12px; font-size: 13px; color: {sec}; }}
</style>
</head>
<body>
  <div class="plate">
    <div class="crop tl"></div><div class="crop tr"></div><div class="crop bl"></div><div class="crop br"></div>
    <div class="topbar mono">
      <div class="topbar-l"><span class="dot"></span><span>PLATE 02 · SELECTED ARTIFACTS</span></div>
      <span>ACTUAL SHIPPED OUTPUT · NO MOCKUPS</span>
    </div>
    <div class="grid">{cards_html}</div>
  </div>
</body>
</html>
"""


def build_ecosystem_svg(theme: str) -> str:
    is_dark = theme == "dark"
    bg = "#0B0B0B" if is_dark else "#FAFAFA"
    card = "#121214" if is_dark else "#FFFFFF"
    card_hi = "#18181D" if is_dark else "#FFFFFF"
    ink = "#ECECEF" if is_dark else "#161618"
    sec = "#A1A1AA" if is_dark else "#525258"
    muted = "#6C6C75" if is_dark else "#84848B"
    rule = "#222226" if is_dark else "#E4E4E2"
    rule_s = "#383840" if is_dark else "#C8C8C4"
    accent = "#FF6B35" if is_dark else "#D9480F"
    pass_c = "#4FD18B" if is_dark else "#1B7F52"
    sans = "-apple-system, BlinkMacSystemFont, 'Inter', 'Segoe UI', 'PingFang SC', sans-serif"
    mono = "ui-monospace, 'SF Mono', 'JetBrains Mono', Menlo, monospace"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="436" viewBox="0 0 1200 436" role="img" aria-labelledby="eco-title eco-desc">
  <title id="eco-title">DwDestiny System Map</title>
  <desc id="eco-desc">Three interconnected layers: Capabilities (my_skill, codex-visual-asset-skills, SkillMap), Orchestration (agent-factory, yonty-bot), and Shipped Tools (Yonty, MoleMonitor, mai-codex-pet).</desc>

  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 1 1 L 9 5 L 1 9" fill="none" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <marker id="arrow-muted" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 1 1 L 9 5 L 1 9" fill="none" stroke="{rule_s}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
  </defs>

  <rect width="1200" height="436" rx="14" fill="{bg}" stroke="{rule}" stroke-width="1"/>
  <g stroke="{rule_s}" stroke-width="1.2" fill="none">
    <path d="M18 32 V18 H32"/>
    <path d="M1168 18 H1182 V32"/>
    <path d="M18 404 V418 H32"/>
    <path d="M1168 418 H1182 V404"/>
  </g>

  <!-- Topbar -->
  <circle cx="56" cy="36" r="3.5" fill="{accent}"/>
  <text x="68" y="40" font-family="{mono}" font-size="12.5" font-weight="600" letter-spacing="1.8" fill="{ink}">PLATE 01 · HOW THE REPOS CONNECT</text>
  <text x="1148" y="40" font-family="{mono}" font-size="12" letter-spacing="1.2" fill="{muted}" text-anchor="end">ONE SYSTEM, NOT RANDOM REPOS</text>
  <line x1="52" y1="54" x2="1148" y2="54" stroke="{rule}" stroke-width="1"/>

  <!-- Column headers -->
  <text x="56" y="92" font-family="{mono}" font-size="12.5" font-weight="700" letter-spacing="1.5" fill="{muted}">01 · CAPABILITIES</text>
  <text x="444" y="92" font-family="{mono}" font-size="12.5" font-weight="700" letter-spacing="1.5" fill="{accent}">02 · ORCHESTRATION</text>
  <text x="832" y="92" font-family="{mono}" font-size="12.5" font-weight="700" letter-spacing="1.5" fill="{pass_c}">03 · SHIPPED TOOLS</text>

  <!-- Connectors -->
  <g fill="none">
    <!-- Col 1 -> Col 2 -->
    <path d="M368 156 H402 V188 H434" stroke="{accent}" stroke-width="1.6" marker-end="url(#arrow)"/>
    <path d="M368 250 H402 V284 H434" stroke="{rule_s}" stroke-width="1.5" marker-end="url(#arrow-muted)"/>
    <path d="M368 344 H402 V284 H434" stroke="{rule_s}" stroke-width="1.5" stroke-dasharray="4 4"/>
    <path d="M368 156 H392 V284 H434" stroke="{rule_s}" stroke-width="1.2" stroke-dasharray="3 4"/>

    <!-- Col 2 -> Col 3 -->
    <path d="M756 188 H792 V156 H824" stroke="{accent}" stroke-width="1.6" marker-end="url(#arrow)"/>
    <path d="M756 188 H792 V250 H824" stroke="{rule_s}" stroke-width="1.5" marker-end="url(#arrow-muted)"/>
    <path d="M756 284 H792 V156 H824" stroke="{rule_s}" stroke-width="1.4" stroke-dasharray="4 4"/>
    <path d="M756 284 H792 V344 H824" stroke="{rule_s}" stroke-width="1.5" marker-end="url(#arrow-muted)"/>
  </g>

  <!-- Col 1: Capabilities -->
  <g transform="translate(52 114)">
    <rect width="316" height="82" rx="10" fill="{card}" stroke="{rule_s}" stroke-width="1"/>
    <text x="20" y="34" font-family="{sans}" font-size="21" font-weight="700" fill="{ink}">my_skill</text>
    <text x="296" y="33" font-family="{mono}" font-size="11.5" fill="{muted}" text-anchor="end">PLUGINS</text>
    <text x="20" y="61" font-family="{sans}" font-size="16" fill="{sec}">Workflow skills · wxops · ui-delivery</text>
  </g>
  <g transform="translate(52 210)">
    <rect width="316" height="82" rx="10" fill="{card}" stroke="{rule_s}" stroke-width="1"/>
    <text x="20" y="34" font-family="{sans}" font-size="20" font-weight="700" fill="{ink}">codex-visual-asset-skills</text>
    <text x="20" y="61" font-family="{sans}" font-size="16" fill="{sec}">Transparent PNG · GIF · sprite atlas</text>
  </g>
  <g transform="translate(52 306)">
    <rect width="316" height="82" rx="10" fill="{card}" stroke="{rule}" stroke-width="1"/>
    <text x="20" y="34" font-family="{sans}" font-size="21" font-weight="700" fill="{ink}">skillmaps.net</text>
    <text x="296" y="33" font-family="{mono}" font-size="11.5" fill="{pass_c}" text-anchor="end">LIVE</text>
    <text x="20" y="61" font-family="{sans}" font-size="16" fill="{sec}">RAG-powered agent skill finder</text>
  </g>

  <!-- Col 2: Orchestration (focal column) -->
  <g transform="translate(440 132)">
    <rect width="316" height="106" rx="10" fill="{card_hi}" stroke="{accent}" stroke-width="1.5"/>
    <rect x="20" y="18" width="8" height="8" transform="rotate(45 24 22)" fill="{accent}"/>
    <text x="38" y="27" font-family="{mono}" font-size="11.5" font-weight="700" letter-spacing="1.2" fill="{accent}">CORE ENGINE</text>
    <text id="ver-agent-factory" x="296" y="27" font-family="{mono}" font-size="11.5" fill="{muted}" text-anchor="end">v0.13.1</text>
    <text x="20" y="59" font-family="{sans}" font-size="24" font-weight="750" fill="{ink}">agent-factory</text>
    <text x="20" y="86" font-family="{sans}" font-size="16" fill="{sec}">Parallel worktrees · cross-model QA</text>
  </g>
  <g transform="translate(440 256)">
    <rect width="316" height="106" rx="10" fill="{card_hi}" stroke="{rule_s}" stroke-width="1.3"/>
    <circle cx="24" cy="22" r="4" fill="{ink}"/>
    <text x="36" y="27" font-family="{mono}" font-size="11.5" font-weight="700" letter-spacing="1.2" fill="{sec}">CHATOPS TEAM</text>
    <text id="ver-yonty-bot" x="296" y="27" font-family="{mono}" font-size="11.5" fill="{muted}" text-anchor="end">v6.9.1</text>
    <text x="20" y="59" font-family="{sans}" font-size="24" font-weight="750" fill="{ink}">yonty-bot</text>
    <text x="20" y="86" font-family="{sans}" font-size="16" fill="{sec}">Feishu / Lark / WeCom · verify gates</text>
  </g>

  <!-- Col 3: Shipped Tools -->
  <g transform="translate(828 114)">
    <rect width="320" height="82" rx="10" fill="{card}" stroke="{rule_s}" stroke-width="1"/>
    <text x="20" y="34" font-family="{sans}" font-size="21" font-weight="700" fill="{ink}">Yonty (yonty.app)</text>
    <text x="300" y="33" font-family="{mono}" font-size="11.5" fill="{pass_c}" text-anchor="end">MACOS</text>
    <text x="20" y="61" font-family="{sans}" font-size="16" fill="{sec}">Claude Code on your own server</text>
  </g>
  <g transform="translate(828 210)">
    <rect width="320" height="82" rx="10" fill="{card}" stroke="{rule_s}" stroke-width="1"/>
    <text x="20" y="34" font-family="{sans}" font-size="21" font-weight="700" fill="{ink}">MoleMonitor</text>
    <text x="300" y="33" font-family="{mono}" font-size="11.5" fill="{muted}" text-anchor="end">SWIFT</text>
    <text x="20" y="61" font-family="{sans}" font-size="16" fill="{sec}">Read-only macOS health sentinel</text>
  </g>
  <g transform="translate(828 306)">
    <rect width="320" height="82" rx="10" fill="{card}" stroke="{rule}" stroke-width="1"/>
    <text x="20" y="34" font-family="{sans}" font-size="21" font-weight="700" fill="{ink}">mai-codex-pet</text>
    <text x="300" y="33" font-family="{mono}" font-size="11.5" fill="{muted}" text-anchor="end">CODEX</text>
    <text x="20" y="61" font-family="{sans}" font-size="16" fill="{sec}">Custom desktop companion pet</text>
  </g>

  <!-- Subtle bottom key -->
  <text x="56" y="414" font-family="{mono}" font-size="11.5" fill="{muted}">→  VERIFIED SKILLS FEED THE FACTORIES; FACTORIES &amp; BOTS SHIP REAL APPS</text>
  <text x="1148" y="414" font-family="{mono}" font-size="11.5" fill="{muted}" text-anchor="end">MEMORIBLOG.COM · WRITING ARCHIVE</text>
</svg>
"""


def main() -> None:
    OUT_README.mkdir(parents=True, exist_ok=True)
    OUT_SOURCE.mkdir(parents=True, exist_ok=True)
    html_dir = TMP / "html"
    html_dir.mkdir(parents=True, exist_ok=True)

    for theme in ("light", "dark"):
        make_codex_specimen(theme)

        # English & Chinese heroes
        for lang, suffix in (("en", ""), ("zh", "-zh")):
            h_html = html_dir / f"hero{suffix}-{theme}.html"
            h_html.write_text(build_hero_html(theme, lang), encoding="utf-8")
            render_html_to_webp(h_html, OUT_README / f"hero{suffix}-{theme}.webp", 1200, 390)

        # Proof wall
        a_html = html_dir / f"artifacts-{theme}.html"
        a_html.write_text(build_artifacts_html(theme), encoding="utf-8")
        render_html_to_webp(a_html, OUT_README / f"artifacts-{theme}.webp", 1200, 778)

        # Pure vector SVG ecosystem map
        eco_svg = OUT_README / f"ecosystem-{theme}.svg"
        eco_svg.write_text(build_ecosystem_svg(theme), encoding="utf-8")
        print(f"wrote {eco_svg.name} ({eco_svg.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
