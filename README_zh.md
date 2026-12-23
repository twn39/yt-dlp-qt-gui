<div align="center">

<img src="logo.png" width="112" height="112" alt="Yt-dlp Qt GUI Logo" />

# Yt-dlp Qt GUI

**基于 PySide6 与 yt-dlp 打造的轻量级现代化跨平台视频下载工具。**

<p>
  <a href="https://github.com/twn39/yt-dlp-qt-gui/actions/workflows/ci.yml"><img src="https://github.com/twn39/yt-dlp-qt-gui/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
  <a href="https://codecov.io/gh/twn39/yt-dlp-qt-gui"><img src="https://codecov.io/gh/twn39/yt-dlp-qt-gui/branch/main/graph/badge.svg" alt="Codecov" /></a>
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white" alt="Python 3.11+" />
  <img src="https://img.shields.io/badge/PySide6-6.10.1+-41CD52?logo=qt&logoColor=white" alt="PySide6 6.10.1+" />
  <img src="https://img.shields.io/badge/yt--dlp-2026.8.19+-FF0000" alt="yt-dlp 2026.8.19+" />
  <img src="https://img.shields.io/badge/License-GPLv3-blue" alt="GPL-3.0 License" />
  <img src="https://img.shields.io/badge/Platform-macOS%20%7C%20Windows%20%7C%20Linux-555555" alt="Platforms" />
</p>

<p>
  <a href="https://bitsbyteslab.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://bitsbyteslab.com/badges/by-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="https://bitsbyteslab.com/badges/by-light.svg" />
      <img alt="Built by bitsbyteslab" src="https://bitsbyteslab.com/badges/by-dark.svg" height="28" />
    </picture>
  </a>
  &nbsp;
  <a href="https://apps.apple.com/app/id6802915035">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://bitsbyteslab.com/badges/espresso-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="https://bitsbyteslab.com/badges/espresso-light.svg" />
      <img alt="Download Espresso for iOS on the App Store — True Color Film Camera" src="https://bitsbyteslab.com/badges/espresso-dark.svg" height="28" />
    </picture>
  </a>
  &nbsp;
  <a href="https://apps.apple.com/app/id6849510458">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://bitsbyteslab.com/badges/photocleaner-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="https://bitsbyteslab.com/badges/photocleaner-light.svg" />
      <img alt="Download PhotoCleaner for iOS on the App Store — Offline Photo Organizer & Storage Slimmer" src="https://bitsbyteslab.com/badges/photocleaner-dark.svg" height="28" />
    </picture>
  </a>
</p>

<p>
  <a href="./README.md">English</a> · <strong>简体中文</strong>
</p>

<p>
  <a href="#-功能特性">功能特性</a> &nbsp;•&nbsp;
  <a href="#-快速开始">快速开始</a> &nbsp;•&nbsp;
  <a href="#-打包构建">打包构建</a> &nbsp;•&nbsp;
  <a href="#-测试与代码检查">测试与检查</a> &nbsp;•&nbsp;
  <a href="#-更多来自-bitsbyteslab-的原生应用">更多应用</a> &nbsp;•&nbsp;
  <a href="#-常见问题">常见问题</a>
</p>

<br />

<img src="./screenshot.png" width="820" alt="Yt-dlp Qt GUI 深色主题主界面" />

<br />
<sub><em>深色主题桌面主界面：并发任务队列、画质预设与实时下载进度监控</em></sub>

</div>

---

## ✨ 功能特性

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🎬 下载与格式控制</h3>
      <ul>
        <li><strong>支持上千站点</strong> — 基于 <code>yt-dlp</code> 内核，覆盖 YouTube、Bilibili、Vimeo、X/Twitter、TikTok 等平台。</li>
        <li><strong>格式解析与预设</strong> — 下载前可预览全部音视频流，也支持最佳画质、4K、1080p、720p 与仅音频一键预设。</li>
        <li><strong>自动音视频合流</strong> — 自动拉取最佳音画分离流，并通过 FFmpeg 无损合并为 MP4。</li>
        <li><strong>断点续传与自动重试</strong> — 支持中断续传与网络波动自动重试，提升大文件下载成功率。</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🚀 并发调度与桌面体验</h3>
      <ul>
        <li><strong>多任务并发调度</strong> — 支持自定义最大并发数与队列排队，提供「全部开始 / 全部停止」批量控制。</li>
        <li><strong>非阻塞丝滑界面</strong> — 独立后台工作线程隔离下载任务，多任务拉流时界面始终流畅响应。</li>
        <li><strong>实时监控与日志</strong> — 进度条、速度、ETA 实时刷新，SQLite 持久化任务状态，独立留存完整日志。</li>
        <li><strong>高效交互操作</strong> — 内置实时搜索过滤、任务排序、右键快捷菜单与拖拽 URL 直接添加。</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🌐 网络与访问控制</h3>
      <ul>
        <li><strong>按任务下载限速</strong> — 支持为任务配置带宽上限，避免下载占满网络。</li>
        <li><strong>HTTP / SOCKS 代理</strong> — 内置代理设置，轻松应对地区或网络访问限制。</li>
        <li><strong>Cookie 与指纹伪装</strong> — 支持读取本地浏览器 Cookie，并集成 <code>curl_cffi</code> 模拟浏览器 TLS 指纹。</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>📦 轻量架构与工程规范</h3>
      <ul>
        <li><strong>极简 Qt 运行时</strong> — 仅依赖 <code>PySide6-Essentials</code>，剔除 WebEngine 与冗余附加模块。</li>
        <li><strong>跨平台精简打包</strong> — 支持 macOS / Windows / Linux 独立构建，macOS 自动执行单架构瘦身。</li>
        <li><strong>完善质量保障</strong> — 面向 Python 3.11–3.14，由 <code>pytest-qt</code>、<code>ruff</code> 与 <code>ty</code> 持续校验。</li>
      </ul>
    </td>
  </tr>
</table>

---

## 🚀 快速开始

### 环境要求

| 依赖项 | 版本 / 要求 | 说明 |
| :--- | :--- | :--- |
| **Python** | `3.11` – `3.14`（`>=3.11, <3.15`） | 程序运行环境 |
| **[uv](https://github.com/astral-sh/uv)** | 最新版 | 推荐的依赖与虚拟环境管理工具 |
| **[FFmpeg](https://ffmpeg.org/)** | 已安装并加入 `PATH` | 音视频分离流合并必需 |
| **[Deno](https://deno.com/)** | 推荐安装 | 用于 YouTube 格式提取的 JS 运行时 |

### 安装与启动

```bash
# 1. 克隆仓库
git clone https://github.com/twn39/yt-dlp-qt-gui.git
cd yt-dlp-qt-gui

# 2. 同步项目依赖
uv sync

# 3. 启动图形界面
uv run yt-dlp-qt-gui
```

<details>
<summary><strong>命令行参数</strong></summary>

```bash
uv run yt-dlp-qt-gui --version   # 查看当前版本号
uv run yt-dlp-qt-gui --help      # 查看命令行帮助
```

</details>

---

## 📦 打包构建

打包所需依赖（`pyinstaller`、`pillow`）已包含在默认 `dev` 组中，执行 `uv sync` 即可就绪。

```bash
# 一键打包（推荐，内置 Qt 白名单过滤与体积优化）
uv run python build.py

# macOS 打包并直接安装到 /Applications
uv run python build.py --install
```

| 平台 | 构建产物 | 说明 |
| :--- | :--- | :--- |
| **macOS** | `dist/yt-dlp-qt-gui.app` | 已做单架构裁剪与本地重签名；首次运行需在「系统设置」中放行未签名应用 |
| **Windows** | `dist/yt-dlp-qt-gui/yt-dlp-qt-gui.exe` | 独立目录绿色版 |
| **Linux** | `dist/yt-dlp-qt-gui/yt-dlp-qt-gui` | 独立目录可执行包 |

> **提示**：打包后的独立应用仍需要宿主机安装 **FFmpeg**（下载 YouTube 建议同时安装 **Deno**）。

---

## 🧪 测试与代码检查

```bash
# 运行全量测试并输出覆盖率报告
uv run pytest --cov=src/yt_dlp_gui --cov-report=term-missing

# 运行指定测试文件或单个用例
uv run pytest tests/test_ui.py
uv run pytest tests/test_ui.py::test_mainwindow_has_table_view -v

# 代码规范、格式化与静态类型检查
uv run ruff check
uv run ruff format --check
uv run ty check
```

**核心技术栈**：[PySide6-Essentials](https://doc.qt.io/qtforpython/) · [yt-dlp](https://github.com/yt-dlp/yt-dlp) · [curl_cffi](https://github.com/lexiforest/curl_cffi) · [QtAwesome](https://github.com/Spyder-IDE/qtawesome) · [Click](https://click.palletsprojects.com/) · [PyInstaller](https://www.pyinstaller.org/) · [uv](https://github.com/astral-sh/uv) · [Ruff](https://github.com/astral-sh/ruff) · [ty](https://github.com/astral-sh/ty)

---

## 📱 更多来自 bitsbyteslab 的原生应用

秉持同样的工程克制理念打造 —— **100% 本地端侧运行、隐私优先、零云端追踪**。

<table>
  <tr>
    <td width="50%" valign="top">
      <p align="center">
        <a href="https://apps.apple.com/app/id6802915035">
          <picture>
            <source media="(prefers-color-scheme: dark)" srcset="https://bitsbyteslab.com/badges/espresso-card-dark.svg" />
            <source media="(prefers-color-scheme: light)" srcset="https://bitsbyteslab.com/badges/espresso-card-light.svg" />
            <img alt="Download Espresso for iOS on the App Store — Real-Time Metal 3D LUT Film Camera by bitsbyteslab" src="https://bitsbyteslab.com/badges/espresso-card-dark.svg" width="100%" />
          </picture>
        </a>
      </p>
      <p>
        <strong><a href="https://bitsbyteslab.com/apps/espresso/">Espresso — 真实色彩胶片相机</a></strong>
        <br />
        <sub><code>iOS</code> · <code>Metal 3D LUT</code> · <code>Bayer RAW &amp; ProRAW</code> · <code>CoreML ANE</code></sub>
      </p>
      <p>
        基于 Metal 3D <code>.cube</code> LUT 实时渲染与场景线性 Bayer RAW 显影的 iOS 专业胶片模拟相机，支持物理颗粒、高光卤化溢出与 CoreML ANE 2× 神经超分。
      </p>
      <p>
        <a href="https://apps.apple.com/app/id6802915035"><strong>App Store 下载 ↗</strong></a>
        &nbsp;·&nbsp;
        <a href="https://bitsbyteslab.com/apps/espresso/">产品介绍与技术规格</a>
      </p>
    </td>
    <td width="50%" valign="top">
      <p align="center">
        <a href="https://apps.apple.com/app/id6849510458">
          <picture>
            <source media="(prefers-color-scheme: dark)" srcset="https://bitsbyteslab.com/badges/photocleaner-card-dark.svg" />
            <source media="(prefers-color-scheme: light)" srcset="https://bitsbyteslab.com/badges/photocleaner-card-light.svg" />
            <img alt="Download PhotoCleaner for iOS on the App Store — 100% Offline Photo Organizer & Storage Slimmer by bitsbyteslab" src="https://bitsbyteslab.com/badges/photocleaner-card-dark.svg" width="100%" />
          </picture>
        </a>
      </p>
      <p>
        <strong><a href="https://bitsbyteslab.com/apps/photocleaner/">轻拾（PhotoCleaner）— 相册整理与瘦身</a></strong>
        <br />
        <sub><code>iOS</code> · <code>100% 纯离线</code> · <code>4K 视频与实况瘦身</code> · <code>Vision 端侧 AI</code></sub>
      </p>
      <p>
        100% 纯离线原生 iOS 相册清理与空间瘦身工具：按月单手轻划整理、4K 视频与实况照片保留拍摄日期瘦身、本机相似与模糊废片筛查，无账号零上传。
      </p>
      <p>
        <a href="https://apps.apple.com/app/id6849510458"><strong>App Store 下载 ↗</strong></a>
        &nbsp;·&nbsp;
        <a href="https://bitsbyteslab.com/apps/photocleaner/">产品介绍与技术规格</a>
      </p>
    </td>
  </tr>
</table>

<p align="center">
  <a href="https://bitsbyteslab.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://bitsbyteslab.com/badges/homepage-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="https://bitsbyteslab.com/badges/homepage-light.svg" />
      <img alt="Explore more open-source projects and native Apple apps at bitsbyteslab.com" src="https://bitsbyteslab.com/badges/homepage-dark.svg" height="28" />
    </picture>
  </a>
</p>

---

## 📝 常见问题

<details>
<summary><strong>下载失败怎么办？</strong></summary>

- 确认链接有效且当前网络可正常访问目标站点。
- 确认已安装 **FFmpeg** 并加入系统 `PATH`（音视频合流必需）。
- 下载 YouTube 时请确认已安装 **Deno** 或其他受支持的 JS 运行时。
- 遇到风控或地区限制时，可尝试配置代理、导入浏览器 Cookie 或开启 `curl_cffi` 指纹伪装。
- 右键任务点击「查看详细日志」查看 `yt-dlp` 原始报错信息。

</details>

<details>
<summary><strong>FFmpeg 和 Deno 是必须的吗？</strong></summary>

**FFmpeg** 用于合并分离的视频与音频流，缺少时高画质视频无法合流；**Deno**（或其他 JS 运行时）用于 YouTube 提取，未安装时部分 YouTube 格式可能无法解析。

</details>

<details>
<summary><strong>支持哪些视频网站？</strong></summary>

基于 `yt-dlp` 支持上千个主流站点（YouTube、Bilibili、Vimeo、X/Twitter、Instagram、TikTok 等），完整列表见 [yt-dlp 支持站点列表](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md)。

</details>

---

## 🤝 参与贡献与开源协议

欢迎提交 Issue 或 Pull Request！提交前请运行 `uv run pytest && uv run ruff check && uv run ty check`。

- **反馈与贡献**：[GitHub Issues](https://github.com/twn39/yt-dlp-qt-gui/issues) · [Pull Requests](https://github.com/twn39/yt-dlp-qt-gui/pulls)
- **许可证**：GNU General Public License v3.0 — 详见 [LICENSE](LICENSE)
- **致谢**：感谢 [yt-dlp](https://github.com/yt-dlp/yt-dlp)、[PySide6](https://doc.qt.io/qtforpython/)、[QtAwesome](https://github.com/Spyder-IDE/qtawesome) 与 [FFmpeg](https://ffmpeg.org/)
