# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller 配置文件 - macOS 极致精简版
通过排除大量未使用的 Qt 模块和 Python 依赖，显著减小打包体积。
"""

import importlib.metadata
import os
import platform
import sys

from PyInstaller.utils.hooks import collect_data_files, collect_submodules

# 从已安装的包元数据读取版本（与 pyproject.toml 保持同步）
try:
    _app_version = importlib.metadata.version("yt-dlp-qt-gui")
except importlib.metadata.PackageNotFoundError:
    _app_version = "0.0.0-dev"

block_cipher = None

# ============================================================
# 排除列表 - 大幅减小体积的关键
# ============================================================

# 未使用的 PySide6 / Qt 模块（本项目只用 QtCore/QtGui/QtWidgets）
excluded_qt_modules = [
    # Qml / Quick 相关（非常大，通常 100MB+）
    "PySide6.QtQml",
    "PySide6.QtQuick",
    "PySide6.QtQuick3D",
    "PySide6.QtQuickControls2",
    "PySide6.QtQuickTemplates2",
    "PySide6.QtQuickWidgets",
    "PySide6.QtQmlWorkerScript",
    "PySide6.QtQmlMetaObject",
    "PySide6.QtQmlModels",
    # WebEngine 相关（最大的模块，单个模块就 100MB+）
    "PySide6.QtWebEngineCore",
    "PySide6.QtWebEngineWidgets",
    "PySide6.QtWebEngine",
    "PySide6.QtWebChannel",
    "PySide6.QtWebView",
    # 多媒体相关
    "PySide6.QtMultimedia",
    "PySide6.QtMultimediaWidgets",
    "PySide6.QtSpatialAudio",
    # 3D 相关
    "PySide6.Qt3DCore",
    "PySide6.Qt3DRender",
    "PySide6.Qt3DAnimation",
    "PySide6.Qt3DExtras",
    "PySide6.Qt3DInput",
    "PySide6.Qt3DLogic",
    # 网络 / 位置（yt-dlp 自己处理网络）
    "PySide6.QtNetwork",
    "PySide6.QtNetworkAuth",
    "PySide6.QtLocation",
    "PySide6.QtPositioning",
    # 数据库（本项目用 SQLite 内置模块）
    "PySide6.QtSql",
    # OpenGL / 图形
    "PySide6.QtOpenGL",
    "PySide6.QtOpenGLWidgets",
    # 打印
    "PySide6.QtPrintSupport",
    # SVG（qtawesome 用字体图标，不需要 Qt SVG）
    "PySide6.QtSvg",
    "PySide6.QtSvgWidgets",
    # 传感器 / 蓝牙 / NFC / 串口
    "PySide6.QtSensors",
    "PySide6.QtBluetooth",
    "PySide6.QtNfc",
    "PySide6.QtSerialPort",
    "PySide6.QtSerialBus",
    "PySide6.QtCanBus",
    # 图表 / 数据可视化
    "PySide6.QtCharts",
    "PySide6.QtDataVisualization",
    # 虚拟键盘 / 文本转语音
    "PySide6.QtVirtualKeyboard",
    "PySide6.QtTextToSpeech",
    # 测试 / 调试
    "PySide6.QtTest",
    # UI 工具
    "PySide6.QtUiTools",
    "PySide6.QtDesigner",
    "PySide6.QtHelp",
    # State Machine
    "PySide6.QtStateMachine",
    "PySide6.QtStateMachineQmlPlugin",
    # Scxml
    "PySide6.QtScxml",
    # Remote Objects
    "PySide6.QtRemoteObjects",
    # 其它
    "PySide6.QtPdf",
    "PySide6.QtPdfWidgets",
    "PySide6.QtLabs",
]

# 不需要的 Python 模块（只排除明确的开发/测试依赖，不排除标准库以免破坏功能）
excluded_python_modules = [
    # 测试框架（开发依赖，运行时不需要）
    "pytest",
    "_pytest",
    # Tkinter（GUI 用 Qt，不需要 Tk）
    "tkinter",
    "Tkinter",
    # IPython / Jupyter（如果被依赖带进来）
    "IPython",
    "jupyter",
    "notebook",
    # 文档工具
    "sphinx",
    "docutils",
    # 代码检查
    "ruff",
    "pyflakes",
    "pycodestyle",
    # 构建工具
    "setuptools",
    "distutils",
    "wheel",
    "pip",
    # dev 依赖
    "ty",
    "pytest_cov",
    "coverage",
]

# 合并所有排除项
excludes = excluded_qt_modules + excluded_python_modules

# 分析项目依赖
a = Analysis(
    ['src/yt_dlp_gui/__main__.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('dark_theme.qss', '.'),  # 样式文件
        ('src/yt_dlp_gui/resources/logo.jpg', 'src/yt_dlp_gui/resources'),  # 保持原始路径结构
    ] + collect_data_files('curl_cffi'),
    hiddenimports=[
        'PySide6.QtCore',
        'PySide6.QtGui',
        'PySide6.QtWidgets',
        # PySide6-Essentials 不含 PySide6 元包，hook-PySide6 的版本检测会跳过此模块
        'PySide6.support.deprecated',
        'qtawesome',
        'qtawesome.iconic_font',
        'yt_dlp',
        'yt_dlp.extractor',
        'yt_dlp.utils',
        'click',
        *collect_submodules('curl_cffi'),
        # yt-dlp 可能动态加载的模块
        'yt_dlp.networking',
        'yt_dlp.networking.common',
        'yt_dlp.networking.exceptions',
        'yt_dlp.networking.impersonate',
        'yt_dlp.extractor.common',
        'yt_dlp.postprocessor',
        'yt_dlp.postprocessor.common',
        'mutagen',
        'brotli',
        'brotlicffi',
        'certifi',
        'websockets',
        'urllib3',
        'requests',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=excludes,
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

# ============================================================
# 白名单过滤：只保留运行必需的 Qt 框架与插件，拦截插件传递反拉
# ============================================================

_KEEP_QT_FRAMEWORKS_MAC = {'QtCore', 'QtGui', 'QtWidgets', 'QtDBus'}
_KEEP_QT_DLLS_WIN = {'qt6core.dll', 'qt6gui.dll', 'qt6widgets.dll', 'qt6dbus.dll'}
_KEEP_QT_LIBS_LINUX = (
    'libqt6core.',
    'libqt6gui.',
    'libqt6widgets.',
    'libqt6dbus.',
    'libqt6xcbqpa.',
    'libqt6waylandclient.',
    'libqt6waylandeglclienthwintegration.',
    'libqt6wlshellintegration.',
    'libqt6opengl.',
)

_KEEP_IMAGEFORMATS = {'qjpeg', 'libqjpeg', 'qico', 'libqico'}
_KEEP_PLATFORMS_MAC = {'libqcocoa.dylib'}
_KEEP_PLATFORMS_WIN = {'qwindows.dll'}
_KEEP_PLATFORMS_LINUX_PREFIXES = ('libqxcb.', 'libqwayland')

_DROP_QT_SUBDIRS = {'translations', 'qml', 'metatypes', 'libexec'}
_KEEP_PLUGIN_DIRS_LINUX_EXTRA = {
    'platformthemes',
    'wayland-decoration-client',
    'wayland-graphics-integration-client',
    'wayland-shell-integration',
    'xcbglintegrations',
}


def _is_unwanted_qt_entry(tup) -> bool:
    """判断 PyInstaller 收集的条目是否为不需要的 Qt 资产/插件/库"""
    dest = (tup[0] if isinstance(tup, (list, tuple)) else str(tup)).replace('\\', '/')
    parts = dest.split('/')

    # 非 PySide6 条目不干预
    if 'PySide6' not in parts:
        return False

    ps_idx = parts.index('PySide6')
    rel = parts[ps_idx + 1 :]
    if not rel:
        return False

    # 1. 排除不必要的 Qt 子目录（翻译、QML、元类型、libexec）
    if rel[0] == 'Qt' and len(rel) >= 2:
        if rel[1] in _DROP_QT_SUBDIRS:
            return True

        # 2. Qt/plugins 白名单过滤
        if rel[1] == 'plugins' and len(rel) >= 3:
            plugin_dir = rel[2]
            filename = rel[-1].lower()
            stem = os.path.splitext(filename)[0]

            if plugin_dir == 'platforms':
                if sys.platform == 'darwin':
                    return filename not in _KEEP_PLATFORMS_MAC
                if sys.platform == 'win32':
                    return filename not in _KEEP_PLATFORMS_WIN
                return not filename.startswith(_KEEP_PLATFORMS_LINUX_PREFIXES)

            if plugin_dir == 'styles':
                return False

            if plugin_dir == 'imageformats':
                return stem not in _KEEP_IMAGEFORMATS

            if sys.platform.startswith('linux') and plugin_dir in _KEEP_PLUGIN_DIRS_LINUX_EXTRA:
                return False

            # 其余插件目录（iconengines/tls/generic/platforminputcontexts/sqldrivers 等）全部排除
            return True

        # 3. Qt/lib 框架与共享库白名单过滤
        if rel[1] == 'lib' and len(rel) >= 3:
            entry = rel[2]
            entry_lower = entry.lower()
            if sys.platform == 'darwin':
                if entry.endswith('.framework'):
                    return entry[: -len('.framework')] not in _KEEP_QT_FRAMEWORKS_MAC
                if entry_lower.startswith(('libav', 'libsw', 'libqt6')):
                    return True
            elif sys.platform.startswith('linux'):
                if entry_lower.startswith('libqt6'):
                    return not entry_lower.startswith(_KEEP_QT_LIBS_LINUX)

    # 4. Windows 下 PySide6 根目录的 Qt6*.dll 与软件 OpenGL 渲染器
    if sys.platform == 'win32' and len(rel) == 1:
        name_lower = rel[0].lower()
        if name_lower == 'opengl32sw.dll':
            return True
        if name_lower.startswith('qt6') and name_lower.endswith('.dll'):
            return name_lower not in _KEEP_QT_DLLS_WIN

    return False


a.datas = [d for d in a.datas if not _is_unwanted_qt_entry(d)]
a.binaries = [b for b in a.binaries if not _is_unwanted_qt_entry(b)]

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

# macOS 上按本机架构裁剪 PySide6 universal2 胖二进制，可节省约一半 Qt 体积
_target_arch = platform.machine() if sys.platform == 'darwin' else None

# 生成可执行文件
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='yt-dlp-qt-gui',
    debug=False,
    bootloader_ignore_signals=False,
    strip=True,              # 启用 strip，移除符号表（macOS/Linux 有效）
    upx=True,                # 启用 UPX 压缩（如果系统安装了 UPX）
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=True,
    target_arch=_target_arch,
    codesign_identity=None,
    entitlements_file=None,
    icon='logo.icns',
)

# 收集所有输出到目录
coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=True,              # 启用 strip
    upx=True,                # 启用 UPX
    upx_exclude=[],          # UPX 排除列表
    name='yt-dlp-qt-gui',
)

# 打包为 macOS .app Bundle
app = BUNDLE(
    coll,
    name='yt-dlp-qt-gui.app',
    icon='logo.icns',
    bundle_identifier='com.yt-dlp-gui.app',
    info_plist={
        'CFBundleDisplayName': 'yt-dlp GUI',
        'CFBundleName': 'yt-dlp-qt-gui',
        'CFBundleShortVersionString': _app_version,
        'CFBundleVersion': _app_version,
        'LSApplicationCategoryType': 'public.app-category.video',
        'NSHighResolutionCapable': True,
        'NSRequiresAquaSystemAppearance': False,  # 允许深色模式
        'LSEnvironment': {
            'PATH': '/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin'
        },
    },
)
