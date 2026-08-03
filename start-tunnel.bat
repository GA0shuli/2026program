:: 小排圈 - 内网穿透启动脚本
:: 第一步：从 https://natapp.cn 下载 Windows 客户端 natapp.exe 放到当前文件夹
:: 第二步：双击运行本脚本

@echo off
chcp 65001 >nul
cd /d "%~dp0"

if not exist "natapp.exe" (
    echo ❌ 请先从 https://natapp.cn/#download 下载 natapp.exe 放到此文件夹
    echo.
    pause
    exit /b
)

echo 🏐 小排圈 - 正在建立公网隧道...
echo.
echo 公网地址: http://s756649a.natappfree.cc
echo.
echo 按 Ctrl+C 停止
echo ========================================

natapp.exe -authtoken=78cabfd664c6494a
