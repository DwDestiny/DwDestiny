<p align="center">
  <a href="./README.md">English</a> ·
  <b>简体中文</b> ·
  <a href="https://memoriblog.com">memoriblog.com ↗</a> ·
  <a href="https://yonty.app">yonty.app ↗</a> ·
  <a href="https://skillmaps.net">skillmaps.net ↗</a> ·
  <a href="https://x.com/Dang20261023">X ↗</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/hero-zh-dark.webp">
  <source media="(prefers-color-scheme: light)" srcset="./assets/readme/hero-zh-light.webp">
  <img src="./assets/readme/hero-zh-light.webp" width="100%" alt="Dang（@DwDestiny）— AI 产品经理 / 独立开发者。把 AI Agent 做成真正能交付的系统。">
</picture>

<p align="center">
  <a href="https://memoriblog.com"><img src="https://img.shields.io/badge/WEB-MEMORIBLOG.COM-161618?style=flat-square&labelColor=525258" alt="个人网站：memoriblog.com"></a>
  <a href="https://yonty.app"><img src="https://img.shields.io/badge/APP-YONTY.APP-161618?style=flat-square&labelColor=525258" alt="产品：yonty.app"></a>
  <a href="https://skillmaps.net"><img src="https://img.shields.io/badge/FINDER-SKILLMAPS.NET-161618?style=flat-square&labelColor=525258" alt="SkillMap：skillmaps.net"></a>
  <a href="https://dwdestiny.github.io/agent-factory/"><img src="https://img.shields.io/badge/SITE-AGENT--FACTORY-D9480F?style=flat-square&labelColor=525258" alt="Agent Factory 交互站"></a>
  <a href="https://x.com/Dang20261023"><img src="https://img.shields.io/badge/X-%40DANG20261023-161618?style=flat-square&labelColor=525258" alt="X：@Dang20261023"></a>
</p>

<p align="center">
  <a href="https://github.com/DwDestiny?tab=followers"><img src="https://img.shields.io/github/followers/DwDestiny?style=flat-square&label=FOLLOWERS&labelColor=525258&color=161618" alt="GitHub Followers"></a>
  <a href="https://github.com/DwDestiny?tab=repositories"><img src="https://img.shields.io/github/stars/DwDestiny?style=flat-square&label=STARS&labelColor=525258&color=D9480F" alt="GitHub Stars"></a>
</p>

---

### Dang

**AI 产品经理 · 独立开发者** · 北京

以前做数据和 AI 产品经理，现在全职独立开发。主要做一件事：把编码 Agent、RAG 和 MCP 从容易翻车的长提示词，变成能稳定交付的工程系统，包括**多工作树软件工厂、群聊协作研发团队、可复用 Skill 产线和原生 macOS 工具**。

我更在意那些不抢镜、但决定系统能不能长期跑下去的部分：**硬闸门、服务端复跑校验、跨模型验收和可复现的 Skill**。

---

## 仓库怎么串在一起

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/ecosystem-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/readme/ecosystem-light.svg">
  <img src="./assets/readme/ecosystem-light.svg" width="100%" alt="三层协作关系：能力层（my_skill、codex-visual-asset-skills、skillmaps.net）支撑编排层（agent-factory、yonty-bot），再交付到工具层（Yonty、MoleMonitor、mai-codex-pet）。">
</picture>

## 实绩样张

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/artifacts-dark.webp">
  <source media="(prefers-color-scheme: light)" srcset="./assets/readme/artifacts-light.webp">
  <img src="./assets/readme/artifacts-light.webp" width="100%" alt="来自公开仓库的四张实绩图：agent-factory 精密工位、yonty-bot 校验道闸、my_skill 叠图晕染效果、codex-visual-asset-skills 透明抠图与精灵图集。">
</picture>

## 开源项目

| 项目 | 做什么 | 技术栈 | 许可 |
| --- | --- | --- | --- |
| [**agent-factory**](https://github.com/DwDestiny/agent-factory) | 把 Claude Code、Codex 和 Antigravity 编排成多 git worktree 软件工厂，带跨模型 QA、增量 CI 和实时看板。（[交互站 ↗](https://dwdestiny.github.io/agent-factory/)） | Shell · Python · HTML | MIT |
| [**yonty-bot**](https://github.com/DwDestiny/yonty-bot) | 部署在飞书/Lark 与企业微信里的多智能体研发团队，独立分支执行，同事提需求需主人审批，服务端自己复跑验证命令。 | Python · JS · Docker | MIT |
| [**codex-visual-asset-skills**](https://github.com/DwDestiny/codex-visual-asset-skills) | 给 Codex 用的视觉素材产线：纯色底生图 → 干净透明 PNG、连续动画帧、GIF 预览和 spritesheet atlas。 | Python | MIT |
| [**my_skill**](https://github.com/DwDestiny/my_skill) | 沉淀可复用、可测试的 Agent Skill 与插件合集：`wxops`、`ui-delivery`、`design-techniques`、`geb-project-doc-system`、`video-craft`、`product-expert`。 | Python · TS · Shell | MIT |
| [**MoleMonitor**](https://github.com/DwDestiny/MoleMonitor) | 只读 macOS 14+ 菜单栏健康哨兵，基于原生传感器检查 CPU、内存、温度、磁盘和耗电，配会跑的比熊状态图标。 | Swift · Python | GPL-3.0 |
| [**mai-codex-pet**](https://github.com/DwDestiny/mai-codex-pet) | 打包好的 Codex Desktop 自定义桌面宠物「麦总」（戴墨镜的白色比熊）。 | Shell · GIF | MIT |

## 已上线产品与写作

| 产品 | 简介 | 入口 |
| --- | --- | --- |
| **Yonty** | 商业 macOS 客户端，把官方 Claude Code 跑在自己的服务器上，合上电脑也能接着跑。 | [yonty.app ↗](https://yonty.app) · [更新日志](https://github.com/DwDestiny/yonty-changelog) |
| **SkillMap** | 基于 RAG 的 Agent Skill 搜索引擎，提供可信信号与一键安装。 | [skillmaps.net ↗](https://skillmaps.net) |
| **memoriblog.com** | 个人站点与文章归档，记录 AI 产品、Agent 和独立开发的真实实践。 | [memoriblog.com ↗](https://memoriblog.com) |

## 快速试跑

```bash
# 30 秒免密钥体验 Agent Factory 本地沙盒
npx @destinydw/agent-factory --demo

# 全局安装 Codex 视觉素材 Skills
npx skills add DwDestiny/codex-visual-asset-skills --skill '*' -g -a codex -y

# 30 秒体验 Yonty Bot 本地演示
git clone https://github.com/DwDestiny/yonty-bot && cd yonty-bot && python3 scripts/demo.py --auto --fast
```

## 实时公开数据

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/generated/telemetry-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/generated/telemetry-light.svg">
  <img src="./assets/generated/telemetry-light.svg" width="100%" alt="由 GitHub Actions 每日自动更新的公开统计：近 12 个月公开贡献、原创仓库 Star、Fork、活跃天数、52 周热力图与公开语言占比。">
</picture>

<p align="center">
  <sub>由 GitHub Actions 每日自动抓取公开数据更新，不含私有仓库 · <a href="./.github/scripts/update_telemetry.py">生成脚本</a> · <a href="./README.md">English Version →</a></sub>
</p>
