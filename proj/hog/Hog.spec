# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['hog_gui.py'],
    pathex=[],
    binaries=[],
    datas=[('gui-files', 'gui-files')],
    hiddenimports=['default_graphics'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=['C:/Users/芮奥运/AppData/Local/Temp/opencode/chdir_meipass.py'],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Hog',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
