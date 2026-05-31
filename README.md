<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/Version-1.0.0-orange.svg" alt="v1.0.0">
  <img src="https://img.shields.io/badge/Tests-82%20Passed-success.svg" alt="Tests">
</p>

<h1 align="center">🦐 TermHUD - Universal Terminal HUD Engine</h1>

<p align="center">
  <strong>通用终端实时状态栏引擎</strong> — 通过 JSON stdin 为任意 CLI 工具渲染精美实时状态栏
</p>

---

**[English](#english)** · **[简体中文](#简体中文)** · **[繁體中文](#繁體中文)**

---

<a id="简体中文"></a>

## 🎉 项目介绍 | [🇺🇸 English](#english) | [🇹🇼 繁體中文](#繁體中文)

**TermHUD** 是一个轻量级的通用终端 HUD（抬头显示）引擎。它通过 stdin 接收任意 JSON 数据流，利用 Python Rich 库实时渲染精美的终端状态栏。

### 💡 解决的痛点

- **终端工具缺乏实时状态反馈**：大多数 CLI 工具只能通过纯文本输出进度信息，缺乏直观的可视化状态展示
- **现有 HUD 方案绑定特定工具**：如 claude-hud 仅支持 Claude Code，无法通用
- **开发者需要自己实现状态栏渲染**：重复造轮子，浪费时间

### 🌟 自研差异化亮点

| 特性 | TermHUD | 其他方案 |
|------|---------|----------|
| **通用性** | ✅ 任意 CLI 工具均可接入 | ❌ 绑定特定工具 |
| **数据格式** | ✅ 标准 JSON stdin 管道 | ❌ 私有协议 |
| **主题系统** | ✅ 6 种内置主题 | ⚠️ 有限支持 |
| **预设模板** | ✅ 6 种场景预设 | ❌ 无 |
| **依赖** | ✅ 仅需 Rich | ⚠️ 依赖较多 |
| **进度条** | ✅ 自适应颜色 | ⚠️ 基础支持 |

### 🔮 灵感来源

受 GitHub Trending 热门项目 [claude-hud](https://github.com/jarrodwatts/claude-hud) 启发，TermHUD 将其核心理念——终端实时状态显示——扩展为通用的、不绑定任何特定工具的独立引擎。

---

## ✨ 核心特性

- 🎨 **6 种精美主题**：Default、Gruvbox、Dracula、Nord、Solarized、Tokyo Night
- 📊 **多种显示样式**：文本标签、**进度条**（自适应颜色）、**徽章**（高亮标记）
- 🔄 **实时流式渲染**：支持 NDJSON 流式输入，实时更新状态栏
- 📋 **6 种场景预设**：AI 助手、系统监控、构建管线、数据处理、下载管理、Git 操作
- ⚡ **零重型依赖**：仅需 `rich` 一个依赖，安装即用
- 🎛️ **灵活配置**：支持配置文件自定义主题、刷新率、布局
- 🖥️ **紧凑模式**：适合小终端窗口的紧凑显示
- ⏱️ **时间戳显示**：可选的实时时间戳
- 🧪 **完整测试**：82 个单元测试，覆盖所有核心模块
- 📦 **单命令安装**：`pip install termhud` 即可使用

---

## 🚀 快速开始

### 环境要求

- **Python** 3.8 或更高版本
- **pip** 包管理器

### 安装

```bash
# 从 PyPI 安装（推荐）
pip install termhud

# 从源码安装
git clone https://github.com/gitstq/TermHUD.git
cd TermHUD
pip install -e .
```

### 一键运行

```bash
# 基本用法：通过管道传入 JSON
echo '{"title":"My App","left":[{"label":"CPU","value":"45%","icon":"🖥️"}]}' | termhud --single

# 使用 Dracula 主题
echo '{"left":[{"label":"Status","value":"Running","icon":"✅","style":"badge"}]}' | termhud --single -t dracula

# 查看所有主题
termhud --list-themes

# 查看所有预设
termhud --list-presets

# 运行交互式演示
termhud --demo

# 使用预设模板
termhud --preset ai-assistant --theme tokyo

# 初始化配置文件
termhud --init-config
```

---

## 📖 详细使用指南

### JSON 数据格式

TermHUD 通过 stdin 接收 JSON 数据，格式如下：

```json
{
  "title": "应用名称（可选）",
  "message": "状态消息（可选）",
  "left": [
    {"label": "标签", "value": "值", "icon": "🔥", "color": "green"}
  ],
  "center": [
    {"label": "进度", "style": "progress", "progress": 75, "icon": "⏳"}
  ],
  "right": [
    {"label": "状态", "value": "活跃", "style": "badge", "icon": "🟢"}
  ]
}
```

### 显示样式说明

| 样式 | 说明 | 示例 |
|------|------|------|
| `text` | 默认文本显示 | `CPU: 45%` |
| `progress` | 进度条显示（0-100） | `████████░░░░ 67%` |
| `badge` | 高亮徽章显示 | `[Active]` |

### 流式模式（NDJSON）

支持逐行传入多个 JSON 对象实现实时更新：

```bash
# 模拟下载进度
cat examples/streaming.ndjson | termhud --theme nord
```

### 命令行参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `-t, --theme` | 颜色主题 | `default` |
| `-r, --refresh-rate` | 刷新间隔（秒） | `0.5` |
| `-c, --compact` | 紧凑模式 | `false` |
| `--timestamp` | 显示时间戳 | `false` |
| `-p, --preset` | 使用预设模板 | - |
| `--single` | 单次渲染模式 | `false` |
| `--demo` | 交互式演示 | `false` |
| `--list-themes` | 列出所有主题 | - |
| `--list-presets` | 列出所有预设 | - |
| `--init-config` | 初始化配置文件 | - |
| `--config` | 指定配置文件路径 | - |
| `--verbose` | 详细错误输出 | `false` |

### 配置文件

在项目根目录创建 `.termhud.json`：

```json
{
  "theme": "dracula",
  "refresh_rate": 0.3,
  "compact": false,
  "show_timestamp": true
}
```

### 集成到你的 CLI 工具

只需让你的程序输出 JSON 到 stdout，然后通过管道传给 TermHUD：

```python
import json
import sys
import time

for i in range(101):
    data = {
        "title": "My Tool",
        "left": [
            {"label": "Progress", "icon": "⏳", "style": "progress", "progress": i}
        ],
        "right": [
            {"label": "Step", "icon": "📦", "value": f"{i}/100"}
        ]
    }
    print(json.dumps(data), flush=True)
    time.sleep(0.1)
```

```bash
python my_tool.py | termhud --theme gruvbox
```

---

## 💡 设计思路与迭代规划

### 设计理念

1. **管道哲学**：遵循 Unix 管道设计哲学，通过 stdin/stdout 传递数据，与任何 CLI 工具无缝集成
2. **JSON 即接口**：使用标准 JSON 作为数据格式，降低集成门槛，任何语言都可轻松对接
3. **渲染与数据分离**：TermHUD 只负责渲染，不关心数据来源，实现真正的通用性

### 技术选型原因

- **Python**：开发者生态最丰富，JSON 处理最便捷
- **Rich**：Python 生态中最强大的终端渲染库，支持颜色、进度条、面板等
- **零额外依赖**：除 Rich 外无其他运行时依赖，安装快速、体积小巧

### 后续迭代计划

- [ ] 🎨 支持自定义主题文件（TOML/JSON 格式）
- [ ] 🔌 插件系统：支持自定义指标计算器
- [ ] 📊 内置系统指标采集器（CPU、内存、磁盘）
- [ ] 🌐 Web Dashboard 模式：通过 WebSocket 推送到浏览器
- [ ] 📦 发布到 PyPI
- [ ] 🐳 Docker 镜像支持

---

## 📦 打包与部署指南

### 作为 Python 包安装

```bash
pip install termhud
```

### 从源码构建

```bash
git clone https://github.com/gitstq/TermHUD.git
cd TermHUD
pip install -e ".[dev]"   # 开发模式（含测试依赖）
pip install -e .           # 仅安装
```

### 兼容环境

| 环境 | 最低版本 | 推荐版本 |
|------|----------|----------|
| Python | 3.8 | 3.10+ |
| Rich | 13.0 | 15.0+ |
| OS | Linux/macOS/Windows | 任意 |

---

## 🤝 贡献指南

我们欢迎所有形式的贡献！请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

### 快速开始

```bash
git clone https://github.com/gitstq/TermHUD.git
cd TermHUD
pip install -e ".[dev]"
pytest  # 运行测试
```

### 提交规范

遵循 [Angular Commit Convention](https://www.conventionalcommits.org/)：

```
feat: 新增功能
fix: 修复问题
docs: 文档更新
refactor: 代码重构
test: 测试相关
```

---

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。

---

<a id="english"></a>

## 🎉 Introduction | [🇨🇳 简体中文](#简体中文) | [🇹🇼 繁體中文](#繁體中文)

**TermHUD** is a lightweight, universal terminal HUD (Heads-Up Display) engine. It receives JSON data streams via stdin and renders beautiful real-time status bars in the terminal using the Python Rich library.

### 💡 Problem It Solves

- **Lack of real-time status feedback in terminal tools**: Most CLI tools can only output progress as plain text
- **Existing HUD solutions are tool-specific**: Solutions like claude-hud only work with Claude Code
- **Developers reinvent the wheel**: Everyone builds their own status bar rendering

### 🌟 Key Differentiators

| Feature | TermHUD | Others |
|----------|---------|--------|
| **Universality** | ✅ Works with any CLI tool | ❌ Tied to specific tools |
| **Data Format** | ✅ Standard JSON stdin | ❌ Proprietary protocols |
| **Themes** | ✅ 6 built-in themes | ⚠️ Limited |
| **Presets** | ✅ 6 scenario presets | ❌ None |
| **Dependencies** | ✅ Only Rich required | ⚠️ Heavy deps |
| **Progress Bars** | ✅ Adaptive colors | ⚠️ Basic |

---

## ✨ Core Features

- 🎨 **6 Beautiful Themes**: Default, Gruvbox, Dracula, Nord, Solarized, Tokyo Night
- 📊 **Multiple Display Styles**: Text labels, **progress bars** (adaptive colors), **badges** (highlighted)
- 🔄 **Real-time Streaming**: NDJSON streaming input with live status bar updates
- 📋 **6 Scenario Presets**: AI Assistant, System Monitor, Build Pipeline, Data Processing, Download Manager, Git Ops
- ⚡ **Zero Heavy Dependencies**: Only requires `rich` — install and go
- 🎛️ **Flexible Configuration**: Config file support for themes, refresh rate, layout
- 🖥️ **Compact Mode**: Space-efficient display for small terminals
- ⏱️ **Timestamp Display**: Optional real-time timestamps
- 🧪 **Full Test Coverage**: 82 unit tests covering all core modules
- 📦 **Single Command Install**: `pip install termhud`

---

## 🚀 Quick Start

### Requirements

- **Python** 3.8+
- **pip** package manager

### Installation

```bash
# Install from PyPI (recommended)
pip install termhud

# Install from source
git clone https://github.com/gitstq/TermHUD.git
cd TermHUD
pip install -e .
```

### Usage

```bash
# Basic: pipe JSON to termhud
echo '{"title":"My App","left":[{"label":"CPU","value":"45%","icon":"🖥️"}]}' | termhud --single

# With Dracula theme
echo '{"left":[{"label":"Status","value":"Running","icon":"✅","style":"badge"}]}' | termhud --single -t dracula

# List all themes
termhud --list-themes

# List all presets
termhud --list-presets

# Interactive demo
termhud --demo

# Use a preset
termhud --preset ai-assistant --theme tokyo

# Initialize config file
termhud --init-config
```

---

## 📖 Detailed Guide

### JSON Data Format

```json
{
  "title": "App Name (optional)",
  "message": "Status message (optional)",
  "left": [
    {"label": "Label", "value": "Value", "icon": "🔥", "color": "green"}
  ],
  "center": [
    {"label": "Progress", "style": "progress", "progress": 75, "icon": "⏳"}
  ],
  "right": [
    {"label": "Status", "value": "Active", "style": "badge", "icon": "🟢"}
  ]
}
```

### Display Styles

| Style | Description | Example |
|-------|-------------|---------|
| `text` | Default text display | `CPU: 45%` |
| `progress` | Progress bar (0-100) | `████████░░░░ 67%` |
| `badge` | Highlighted badge | `[Active]` |

### Streaming Mode (NDJSON)

```bash
cat examples/streaming.ndjson | termhud --theme nord
```

### CLI Arguments

| Flag | Description | Default |
|------|-------------|---------|
| `-t, --theme` | Color theme | `default` |
| `-r, --refresh-rate` | Refresh interval (seconds) | `0.5` |
| `-c, --compact` | Compact mode | `false` |
| `--timestamp` | Show timestamp | `false` |
| `-p, --preset` | Use a preset template | - |
| `--single` | Single render mode | `false` |
| `--demo` | Interactive demo | `false` |
| `--list-themes` | List all themes | - |
| `--list-presets` | List all presets | - |
| `--init-config` | Initialize config file | - |
| `--config` | Config file path | - |
| `--verbose` | Verbose error output | `false` |

### Integration with Your CLI Tool

```python
import json, sys, time

for i in range(101):
    data = {
        "title": "My Tool",
        "left": [{"label": "Progress", "icon": "⏳", "style": "progress", "progress": i}],
        "right": [{"label": "Step", "icon": "📦", "value": f"{i}/100"}]
    }
    print(json.dumps(data), flush=True)
    time.sleep(0.1)
```

```bash
python my_tool.py | termhud --theme gruvbox
```

---

## 💡 Design Philosophy & Roadmap

### Design Principles

1. **Unix Pipeline Philosophy**: stdin/stdout data flow, seamless integration with any CLI
2. **JSON as Interface**: Standard JSON format, low integration barrier for any language
3. **Separation of Concerns**: TermHUD only renders — it doesn't care where data comes from

### Roadmap

- [ ] 🎨 Custom theme files (TOML/JSON)
- [ ] 🔌 Plugin system for custom metric calculators
- [ ] 📊 Built-in system metrics collector (CPU, memory, disk)
- [ ] 🌐 Web Dashboard mode via WebSocket
- [ ] 📦 Publish to PyPI
- [ ] 🐳 Docker image support

---

## 📦 Packaging & Deployment

```bash
# Install as Python package
pip install termhud

# Build from source
git clone https://github.com/gitstq/TermHUD.git
cd TermHUD
pip install -e ".[dev]"
```

### Compatibility

| Environment | Minimum | Recommended |
|-------------|---------|-------------|
| Python | 3.8 | 3.10+ |
| Rich | 13.0 | 15.0+ |
| OS | Linux/macOS/Windows | Any |

---

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

---

## 📄 License

[MIT License](LICENSE)

---

<a id="繁體中文"></a>

## 🎉 專案介紹 | [🇨🇳 简体中文](#简体中文) | [🇺🇸 English](#english)

**TermHUD** 是一個輕量級的通用終端 HUD（抬頭顯示）引擎。它透過 stdin 接收任意 JSON 資料流，利用 Python Rich 函式庫即時渲染精美的終端狀態列。

### 💡 解決的痛點

- **終端工具缺乏即時狀態回饋**：大多數 CLI 工具只能透過純文字輸出進度資訊
- **現有 HUD 方案綁定特定工具**：如 claude-hud 僅支援 Claude Code
- **開發者需要自己實現狀態列渲染**：重複造輪子

### 🌟 自研差異化亮點

| 特性 | TermHUD | 其他方案 |
|------|---------|----------|
| **通用性** | ✅ 任意 CLI 工具均可接入 | ❌ 綁定特定工具 |
| **資料格式** | ✅ 標準 JSON stdin 管道 | ❌ 私有協議 |
| **主題系統** | ✅ 6 種內建主題 | ⚠️ 有限支援 |
| **預設模板** | ✅ 6 種場景預設 | ❌ 無 |
| **依賴** | ✅ 僅需 Rich | ⚠️ 依賴較多 |

---

## ✨ 核心特性

- 🎨 **6 種精美主題**：Default、Gruvbox、Dracula、Nord、Solarized、Tokyo Night
- 📊 **多種顯示樣式**：文字標籤、**進度條**（自適應顏色）、**徽章**（高亮標記）
- 🔄 **即時串流渲染**：支援 NDJSON 串流輸入，即時更新狀態列
- 📋 **6 種場景預設**：AI 助手、系統監控、建置管線、資料處理、下載管理、Git 操作
- ⚡ **零重型依賴**：僅需 `rich` 一個依賴
- 🎛️ **靈活配置**：支援配置檔自訂主題、刷新率、佈局
- 🖥️ **緊湊模式**：適合小終端視窗
- ⏱️ **時間戳顯示**：可選的即時時間戳
- 🧪 **完整測試**：82 個單元測試

---

## 🚀 快速開始

### 環境需求

- **Python** 3.8 或更高版本
- **pip** 套件管理器

### 安裝

```bash
# 從 PyPI 安裝（推薦）
pip install termhud

# 從原始碼安裝
git clone https://github.com/gitstq/TermHUD.git
cd TermHUD
pip install -e .
```

### 一鍵執行

```bash
# 基本用法
echo '{"title":"My App","left":[{"label":"CPU","value":"45%","icon":"🖥️"}]}' | termhud --single

# 使用 Dracula 主題
echo '{"left":[{"label":"Status","value":"Running","icon":"✅","style":"badge"}]}' | termhud --single -t dracula

# 查看所有主題
termhud --list-themes

# 查看所有預設
termhud --list-presets

# 執行互動式演示
termhud --demo

# 使用預設模板
termhud --preset ai-assistant --theme tokyo

# 初始化配置檔
termhud --init-config
```

---

## 📖 詳細使用指南

### JSON 資料格式

```json
{
  "title": "應用名稱（可選）",
  "message": "狀態訊息（可選）",
  "left": [
    {"label": "標籤", "value": "值", "icon": "🔥", "color": "green"}
  ],
  "center": [
    {"label": "進度", "style": "progress", "progress": 75, "icon": "⏳"}
  ],
  "right": [
    {"label": "狀態", "value": "活躍", "style": "badge", "icon": "🟢"}
  ]
}
```

### 顯示樣式說明

| 樣式 | 說明 | 範例 |
|------|------|------|
| `text` | 預設文字顯示 | `CPU: 45%` |
| `progress` | 進度條顯示（0-100） | `████████░░░░ 67%` |
| `badge` | 高亮徽章顯示 | `[Active]` |

### 串流模式（NDJSON）

```bash
cat examples/streaming.ndjson | termhud --theme nord
```

### 整合到你的 CLI 工具

```python
import json, sys, time

for i in range(101):
    data = {
        "title": "My Tool",
        "left": [{"label": "Progress", "icon": "⏳", "style": "progress", "progress": i}],
        "right": [{"label": "Step", "icon": "📦", "value": f"{i}/100"}]
    }
    print(json.dumps(data), flush=True)
    time.sleep(0.1)
```

```bash
python my_tool.py | termhud --theme gruvbox
```

---

## 💡 設計思路與迭代規劃

### 設計理念

1. **管道哲學**：遵循 Unix 管道設計哲學，透過 stdin/stdout 傳遞資料
2. **JSON 即介面**：使用標準 JSON 作為資料格式，降低整合門檻
3. **渲染與資料分離**：TermHUD 只負責渲染，不關心資料來源

### 後續迭代計劃

- [ ] 🎨 支援自訂主題檔案（TOML/JSON 格式）
- [ ] 🔌 外掛系統：支援自訂指標計算器
- [ ] 📊 內建系統指標採集器（CPU、記憶體、磁碟）
- [ ] 🌐 Web Dashboard 模式：透過 WebSocket 推送到瀏覽器
- [ ] 📦 發佈到 PyPI
- [ ] 🐳 Docker 映像支援

---

## 📦 打包與部署指南

```bash
pip install termhud
```

### 相容環境

| 環境 | 最低版本 | 推薦版本 |
|------|----------|----------|
| Python | 3.8 | 3.10+ |
| Rich | 13.0 | 15.0+ |
| OS | Linux/macOS/Windows | 任意 |

---

## 🤝 貢獻指南

請參閱 [CONTRIBUTING.md](CONTRIBUTING.md) 了解詳情。

### 提交規範

遵循 [Angular Commit Convention](https://www.conventionalcommits.org/)：

```
feat: 新增功能
fix: 修復問題
docs: 文件更新
refactor: 程式碼重構
test: 測試相關
```

---

## 📄 開源協議

本專案基於 [MIT License](LICENSE) 開源。

---

<p align="center">
  Made with 🦐 by <a href="https://github.com/gitstq">gitstq</a>
</p>
