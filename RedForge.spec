# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['src/redforge/__main__.py'],
    pathex=['src'],
    binaries=[],
    datas=[
        ('assets/redforge.ico', 'assets'),
    ],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='RedForge',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['assets/redforge.ico'],
)

# ==========================================================
# Filter incompatible bundled system library
# ==========================================================

binaries = [
    binary
    for binary in a.binaries
    if binary[0] != 'libxkbcommon.so.0'
]

coll = COLLECT(
    exe,
    binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='RedForge',
)