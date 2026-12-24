<p align="center">
  <b>English</b> ·
  <a href="./README.zh-CN.md">简体中文</a> ·
  <a href="https://memoriblog.com">memoriblog.com ↗</a> ·
  <a href="https://yonty.app">yonty.app ↗</a> ·
  <a href="https://skillmaps.net">skillmaps.net ↗</a> ·
  <a href="https://x.com/Dang20261023">X ↗</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/hero-dark.webp">
  <source media="(prefers-color-scheme: light)" srcset="./assets/readme/hero-light.webp">
  <img src="./assets/readme/hero-light.webp" width="100%" alt="Dang (@DwDestiny) — AI Product Builder and Independent Developer. I build systems that let AI agents ship.">
</picture>

<p align="center">
  <a href="https://memoriblog.com"><img src="https://img.shields.io/badge/WEB-MEMORIBLOG.COM-161618?style=flat-square&labelColor=525258" alt="Website: memoriblog.com"></a>
  <a href="https://yonty.app"><img src="https://img.shields.io/badge/APP-YONTY.APP-161618?style=flat-square&labelColor=525258" alt="App: yonty.app"></a>
  <a href="https://skillmaps.net"><img src="https://img.shields.io/badge/FINDER-SKILLMAPS.NET-161618?style=flat-square&labelColor=525258" alt="Finder: skillmaps.net"></a>
  <a href="https://dwdestiny.github.io/agent-factory/"><img src="https://img.shields.io/badge/SITE-AGENT--FACTORY-D9480F?style=flat-square&labelColor=525258" alt="Interactive Site: Agent Factory"></a>
  <a href="https://x.com/Dang20261023"><img src="https://img.shields.io/badge/X-%40DANG20261023-161618?style=flat-square&labelColor=525258" alt="X: @Dang20261023"></a>
</p>

<p align="center">
  <a href="https://github.com/DwDestiny?tab=followers"><img src="https://img.shields.io/github/followers/DwDestiny?style=flat-square&label=FOLLOWERS&labelColor=525258&color=161618" alt="GitHub Followers"></a>
  <a href="https://github.com/DwDestiny?tab=repositories"><img src="https://img.shields.io/github/stars/DwDestiny?style=flat-square&label=STARS&labelColor=525258&color=D9480F" alt="GitHub Stars"></a>
</p>

---

### Dang

**AI Product Builder & Independent Developer** · Beijing, China

Former data and AI product manager, now shipping full-time as an independent developer. I turn coding agents, RAG, and MCP from fragile prompts into governed systems: **parallel worktree factories, ChatOps engineering teams, reusable skill pipelines, and native macOS tools**.

I care most about the unglamorous parts that keep agentic workflows honest: **hard gates, service-enforced verification, cross-model QA, and reproducible skills**.

---

## System Map

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/ecosystem-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/readme/ecosystem-light.svg">
  <img src="./assets/readme/ecosystem-light.svg" width="100%" alt="System map showing how Capabilities (my_skill, codex-visual-asset-skills, skillmaps.net) feed Orchestration (agent-factory, yonty-bot) which ships tools (Yonty, MoleMonitor, mai-codex-pet).">
</picture>

## Selected Artifacts

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/artifacts-dark.webp">
  <source media="(prefers-color-scheme: light)" srcset="./assets/readme/artifacts-light.webp">
  <img src="./assets/readme/artifacts-light.webp" width="100%" alt="Four shipped visual outputs from DwDestiny repositories: agent-factory isometric bench, yonty-bot verify barrier, my_skill layered ink-reveal, and codex-visual-asset-skills transparent cutouts and sprite atlas.">
</picture>

## Open-Source Projects

| Project | What it does | Stack | License |
| --- | --- | --- | --- |
| [**agent-factory**](https://github.com/DwDestiny/agent-factory) | Turns Claude Code, Codex & Antigravity into a multi-worktree software factory with cross-model QA, incremental CI, and a live telemetry board. [Site&nbsp;↗](https://dwdestiny.github.io/agent-factory/) | Shell · Python · HTML | MIT |
| [**yonty-bot**](https://github.com/DwDestiny/yonty-bot) | Self-hosted multi-agent coding team inside Feishu/Lark & WeCom. Isolated branches, teammate approval gates, and service-re-run verify checks. | Python · JS · Docker | MIT |
| [**codex-visual-asset-skills**](https://github.com/DwDestiny/codex-visual-asset-skills) | Visual asset pipeline for Codex: solid-color AI renders → clean transparent PNG cutouts, animation frames, GIF previews & spritesheet atlas. | Python | MIT |
| [**my_skill**](https://github.com/DwDestiny/my_skill) | Curated monorepo of reusable Agent Skills & Plugins: `wxops`, `ui-delivery`, `design-techniques`, `geb-project-doc-system`, `video-craft`, `product-expert`. | Python · TS · Shell | MIT |
| [**MoleMonitor**](https://github.com/DwDestiny/MoleMonitor) | Read-only macOS 14+ menu bar health sentinel checking CPU, memory, thermal, disk & power with native sensors and a running bichon icon. | Swift · Python | GPL-3.0 |
| [**mai-codex-pet**](https://github.com/DwDestiny/mai-codex-pet) | Custom animated companion pet ("Mai", the sunglasses bichon) packaged for Codex Desktop. | Shell · GIF | MIT |

## Shipped Products & Writing

| Product | Description | Link |
| --- | --- | --- |
| **Yonty** | Commercial macOS app that runs official Claude Code on your own server. Close your laptop and sessions keep running. | [yonty.app ↗](https://yonty.app) · [changelog](https://github.com/DwDestiny/yonty-changelog) |
| **SkillMap** | RAG-powered Agent Skill finder with verified trust signals and one-click install. | [skillmaps.net ↗](https://skillmaps.net) |
| **memoriblog.com** | Personal site and writing archive on AI product engineering, agents, and indie shipping. | [memoriblog.com ↗](https://memoriblog.com) |

## Try the Core Tools

```bash
# 30-second zero-key sandbox for Agent Factory
npx @destinydw/agent-factory --demo

# Install Codex visual asset skills
npx skills add DwDestiny/codex-visual-asset-skills --skill '*' -g -a codex -y

# Run Yonty Bot's 30-second local demo
git clone https://github.com/DwDestiny/yonty-bot && cd yonty-bot && python3 scripts/demo.py --auto --fast
```

## Live Public Telemetry

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/generated/telemetry-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/generated/telemetry-light.svg">
  <img src="./assets/generated/telemetry-light.svg" width="100%" alt="Auto-updated public GitHub telemetry: 12-month public contributions, original stars, forks, active days, 52-week heatmap, and public repository language distribution.">
</picture>

<p align="center">
  <sub>Auto-updated daily by GitHub Actions from public data only · <a href="./.github/scripts/update_telemetry.py">generator script</a> · <a href="./README.zh-CN.md">简体中文版 →</a></sub>
</p>
