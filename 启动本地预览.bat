@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PORT=8000
echo.
echo   正在启动本地预览：http://localhost:%PORT%/play-2d.html
echo   保持这个窗口开着，关掉就停了。
echo.
where py >nul 2>nul
if %errorlevel%==0 (
  start "" http://localhost:%PORT%/play-2d.html
  py -3 -m http.server %PORT%
  goto :end
)
where python >nul 2>nul
if %errorlevel%==0 (
  start "" http://localhost:%PORT%/play-2d.html
  python -m http.server %PORT%
  goto :end
)
echo 没找到 Python。装一个 Python，或者把整个文件夹传到线上托管（GitHub Pages / Vercel）再看。
pause
:end