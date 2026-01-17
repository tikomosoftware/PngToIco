@echo off
if "%~1"=="" (
    echo PNGファイルをこのバッチファイルにドラッグ＆ドロップしてください。
    pause
    exit /b
)

python "%~dp0png_to_ico.py" "%~1"
pause
