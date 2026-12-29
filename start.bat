@echo off
cd /d "%~dp0"
set "PY=py -3"
%PY% --version >nul 2>&1 || set "PY=python"
%PY% -c "import sys; sys.exit(sys.version_info < (3,10))" >nul 2>&1 || (
  echo Python 3.10+ belum terpasang. Unduh di https://www.python.org/downloads/ dan centang "Add python.exe to PATH".
  goto :gagal
)
if not exist ".venv\Scripts\python.exe" %PY% -m venv .venv || goto :gagal
".venv\Scripts\python.exe" -m pip install -q -r requirements.txt || goto :gagal
set "DATABASE_URL="
".venv\Scripts\python.exe" -c "from app import create_app; create_app()" || goto :gagal
echo Server: http://127.0.0.1:5000  (Ctrl+C untuk berhenti)
".venv\Scripts\python.exe" wsgi.py || goto :gagal
exit /b 0
:gagal
echo Gagal. Baca pesan error di atas.
pause
exit /b 1
