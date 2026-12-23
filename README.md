<div align="center">

<img src="logo.png" width="112" height="112" alt="Yt-dlp Qt GUI Logo" />

# Yt-dlp Qt GUI

**A lightweight, modern cross-platform video downloader built with PySide6 and yt-dlp.**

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
  <strong>English</strong> · <a href="./README_zh.md">简体中文</a>
</p>

<p>
  <a href="#-features">Features</a> &nbsp;•&nbsp;
  <a href="#-quick-start">Quick Start</a> &nbsp;•&nbsp;
  <a href="#-packaging">Packaging</a> &nbsp;•&nbsp;
  <a href="#-testing--code-quality">Testing</a> &nbsp;•&nbsp;
  <a href="#-more-apps-by-bitsbyteslab">More Apps</a> &nbsp;•&nbsp;
  <a href="#-faq">FAQ</a>
</p>

<br />

<img src="./screenshot.png" width="820" alt="Yt-dlp Qt GUI Dark Theme Interface" />

<br />
<sub><em>Dark-themed desktop interface with concurrent download queue, format presets, and real-time progress tracking</em></sub>

</div>

---

## ✨ Features

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🎬 Downloading &amp; Format Control</h3>
      <ul>
        <li><strong>1,000+ Sites Supported</strong> — Powered by <code>yt-dlp</code> (YouTube, Bilibili, Vimeo, X/Twitter, TikTok, etc.).</li>
        <li><strong>Format Parsing &amp; Presets</strong> — Inspect available streams before downloading, or pick Best, 4K, 1080p, 720p, or Audio-only.</li>
        <li><strong>Auto Stream Merging</strong> — Automatically selects optimal video/audio tracks and muxes into MP4 via FFmpeg.</li>
        <li><strong>Resume &amp; Auto-Retry</strong> — Continues interrupted downloads and retries transient network errors automatically.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🚀 Scheduling &amp; Desktop UX</h3>
      <ul>
        <li><strong>Concurrent Task Scheduler</strong> — Configurable parallel download slots with queued execution and one-click Start All / Stop All.</li>
        <li><strong>Responsive Non-Blocking UI</strong> — Dedicated background worker threads keep the interface smooth at 60 fps.</li>
        <li><strong>Live Telemetry &amp; Logs</strong> — Real-time progress bars, speed, ETA, SQLite task persistence, and per-task detailed logs.</li>
        <li><strong>Quick Workflow</strong> — Instant search filtering, sorting, context menus, and drag-and-drop URL support.</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🌐 Network &amp; Access Control</h3>
      <ul>
        <li><strong>Download Rate Limiting</strong> — Optional per-task bandwidth caps to keep your network responsive.</li>
        <li><strong>HTTP / SOCKS Proxy</strong> — Built-in proxy configuration for restricted networks.</li>
        <li><strong>Cookies &amp; TLS Impersonation</strong> — Load local browser cookies and use <code>curl_cffi</code> browser fingerprint impersonation.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>📦 Lightweight Architecture</h3>
      <ul>
        <li><strong>Minimal Qt Runtime</strong> — Built strictly on <code>PySide6-Essentials</code> (no WebEngine / Addons bloat).</li>
        <li><strong>Cross-Platform Native Builds</strong> — Slim PyInstaller bundles for macOS, Windows, and Linux with single-arch macOS thinning.</li>
        <li><strong>Clean Engineering</strong> — Typed Python 3.11–3.14 codebase verified by <code>pytest-qt</code>, <code>ruff</code>, and <code>ty</code>.</li>
      </ul>
    </td>
  </tr>
</table>

---

## 🚀 Quick Start

### Prerequisites

| Dependency | Requirement | Purpose |
| :--- | :--- | :--- |
| **Python** | `3.11` – `3.14` (`>=3.11, <3.15`) | Application runtime |
| **[uv](https://github.com/astral-sh/uv)** | Latest | Fast dependency & virtual environment management |
| **[FFmpeg](https://ffmpeg.org/)** | Installed & in `PATH` | Merging separated video and audio streams |
| **[Deno](https://deno.com/)** | Recommended | JavaScript runtime for YouTube extraction |

### Install & Run

```bash
# 1. Clone the repository
git clone https://github.com/twn39/yt-dlp-qt-gui.git
cd yt-dlp-qt-gui

# 2. Sync dependencies
uv sync

# 3. Launch the GUI
uv run yt-dlp-qt-gui
```

<details>
<summary><strong>CLI options</strong></summary>

```bash
uv run yt-dlp-qt-gui --version   # Print installed version
uv run yt-dlp-qt-gui --help      # Show CLI usage
```

</details>

---

## 📦 Packaging

Build tools (`pyinstaller`, `pillow`) are already included in the default `dev` group synced by `uv sync`.

```bash
# Build standalone bundle (recommended, includes Qt whitelist & size optimization)
uv run python build.py

# Build and install directly to /Applications (macOS)
uv run python build.py --install
```

| Platform | Output Artifact | Notes |
| :--- | :--- | :--- |
| **macOS** | `dist/yt-dlp-qt-gui.app` | Single-arch thinned, ad-hoc signed; allow unsigned apps in System Settings on first launch |
| **Windows** | `dist/yt-dlp-qt-gui/yt-dlp-qt-gui.exe` | Self-contained directory bundle |
| **Linux** | `dist/yt-dlp-qt-gui/yt-dlp-qt-gui` | Self-contained directory bundle |

> **Note:** Packaged executables still rely on **FFmpeg** (and **Deno** for YouTube) being installed on the host machine.

---

## 🧪 Testing & Code Quality

```bash
# Run full test suite with coverage report
uv run pytest --cov=src/yt_dlp_gui --cov-report=term-missing

# Run a targeted test file or single test case
uv run pytest tests/test_ui.py
uv run pytest tests/test_ui.py::test_mainwindow_has_table_view -v

# Lint, format verification, and static type check
uv run ruff check
uv run ruff format --check
uv run ty check
```

**Tech Stack:** [PySide6-Essentials](https://doc.qt.io/qtforpython/) · [yt-dlp](https://github.com/yt-dlp/yt-dlp) · [curl_cffi](https://github.com/lexiforest/curl_cffi) · [QtAwesome](https://github.com/Spyder-IDE/qtawesome) · [Click](https://click.palletsprojects.com/) · [PyInstaller](https://www.pyinstaller.org/) · [uv](https://github.com/astral-sh/uv) · [Ruff](https://github.com/astral-sh/ruff) · [ty](https://github.com/astral-sh/ty)

---

## 📱 More Apps by bitsbyteslab

Native Apple apps built with the same engineering craft — **100% on-device, privacy-first, and zero cloud tracking**.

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
        <strong><a href="https://bitsbyteslab.com/en/apps/espresso/">Espresso — True Color Film Cam</a></strong>
        <br />
        <sub><code>iOS</code> · <code>Metal 3D LUT</code> · <code>Bayer RAW &amp; ProRAW</code> · <code>CoreML ANE</code></sub>
      </p>
      <p>
        Real-time Metal 3D <code>.cube</code> LUT film-simulation camera for iOS featuring scene-referred Bayer RAW development, optical halation &amp; organic grain, and CoreML ANE 2× telephoto super-resolution.
      </p>
      <p>
        <a href="https://apps.apple.com/app/id6802915035"><strong>App Store ↗</strong></a>
        &nbsp;·&nbsp;
        <a href="https://bitsbyteslab.com/en/apps/espresso/">Overview &amp; Technical Specs</a>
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
        <strong><a href="https://bitsbyteslab.com/en/apps/photocleaner/">PhotoCleaner — Swipe &amp; Slim</a></strong>
        <br />
        <sub><code>iOS</code> · <code>100% Offline</code> · <code>4K Video &amp; Live Photo</code> · <code>Vision AI</code></sub>
      </p>
      <p>
        100% offline native iOS photo organizer &amp; storage slimmer: month-by-month swipe triage, 4K video &amp; Live Photo compression with original dates intact, on-device duplicate &amp; blur detection, and Safe Trash recovery.
      </p>
      <p>
        <a href="https://apps.apple.com/app/id6849510458"><strong>App Store ↗</strong></a>
        &nbsp;·&nbsp;
        <a href="https://bitsbyteslab.com/en/apps/photocleaner/">Overview &amp; Technical Specs</a>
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

## 📝 FAQ

<details>
<summary><strong>Why did a download fail?</strong></summary>

- Verify that the URL is valid and reachable from your current network.
- Confirm **FFmpeg** is installed and available in `PATH` (required for merging streams).
- Confirm **Deno** (or another supported JS runtime) is installed for YouTube extraction.
- For restricted sites, try configuring a proxy, browser cookies, or `curl_cffi` TLS impersonation.
- Right-click the task and open **View Detailed Log** to inspect the exact `yt-dlp` error output.

</details>

<details>
<summary><strong>Are FFmpeg and Deno mandatory?</strong></summary>

**FFmpeg** is required whenever video and audio streams need to be merged into MP4. **Deno** (or another JS runtime) is strongly recommended for YouTube extraction; without it, certain formats may fail to resolve.

</details>

<details>
<summary><strong>Which websites are supported?</strong></summary>

Powered by `yt-dlp`, thousands of sites are supported including YouTube, Bilibili, Vimeo, X/Twitter, Instagram, and TikTok. See the full [yt-dlp supported sites list](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md).

</details>

---

## 🤝 Contributing & License

Contributions, bug reports, and pull requests are welcome! Before opening a PR, please run `uv run pytest && uv run ruff check && uv run ty check`.

- **Issues & PRs**: [GitHub Issues](https://github.com/twn39/yt-dlp-qt-gui/issues) · [Pull Requests](https://github.com/twn39/yt-dlp-qt-gui/pulls)
- **License**: GNU General Public License v3.0 — see [LICENSE](LICENSE) for details
- **Acknowledgments**: Built upon [yt-dlp](https://github.com/yt-dlp/yt-dlp), [PySide6](https://doc.qt.io/qtforpython/), [QtAwesome](https://github.com/Spyder-IDE/qtawesome), and [FFmpeg](https://ffmpeg.org/)
