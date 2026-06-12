@echo off
REM Jung PDF Translator - Windows Installation Script
REM This script will:
REM 1. Clone the repository
REM 2. Install Python dependencies
REM 3. Create .env file
REM 4. Create desktop shortcut

setlocal enabledelayedexpansion
cls

echo.
echo =========================================================
echo  Jung PDF Translator - Instalator
echo =========================================================
echo.

REM Check if Git is installed
where git >nul 2>nul
if %errorlevel% neq 0 (
    echo ERROR: Git nie jest zainstalowany!
    echo Pobierz Git ze: https://git-scm.com/download/win
    echo.
    pause
    exit /b 1
)

REM Check if Python is installed
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo ERROR: Python nie jest zainstalowany!
    echo Pobierz Python ze: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo [OK] Git zainstalowany
echo [OK] Python zainstalowany
echo.

REM Clone repository
echo [1/4] Klonowanie repozytorium...
git clone https://github.com/rafalnowakkrk-beep/t-umacz-jung-pdf.git
if %errorlevel% neq 0 (
    echo ERROR: Nie udalo sie sklonowac repozytorium!
    pause
    exit /b 1
)
echo [OK] Repozytorium sklonowane
echo.

REM Navigate to project directory
cd t-umacz-jung-pdf

REM Install dependencies
echo [2/4] Instalowanie zaleznosciPython...
python -m pip install --upgrade pip
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Nie udalo sie zainstalowac zaleznosci!
    pause
    exit /b 1
)
echo [OK] Zaleznosci zainstalowane
echo.

REM Create .env file
echo [3/4] Tworzenie pliku .env...
if exist .env (
    echo [OK] Plik .env juz istnieje
) else (
    copy .env.example .env
    echo [OK] Plik .env utworzony
    echo.
    echo WAZNE: Edytuj plik .env i wstaw swoj klucz API!
    echo Otwieranie .env w Notatniku...
    timeout /t 2
    notepad .env
)
echo.

REM Create desktop shortcut
echo [4/4] Tworzenie skrotu na pulpicie...
set "DESKTOP=%USERPROFILE%\Desktop"
set "SCRIPT_PATH=%cd%\translator.py"

REM Create batch file for easy execution
(
    echo @echo off
    echo cd /d "%cd%"
    echo python translator.py %%1
    echo pause
) > "%DESKTOP%\Jung PDF Translator.bat"

echo [OK] Skrot utworzony na pulpicie
echo.

echo =========================================================
echo  Instalacja zakonczena!
echo =========================================================
echo.
echo INSTRUKCJA UZYTKOWANIA:
echo 1. Edytuj plik .env i wstaw swoj klucz API Anthropic
echo 2. Umieść plik PDF do tlumaczenia w folderze projektu
echo 3. Kliknij "Jung PDF Translator.bat" i przeciągnij plik PDF
echo 4. Czekaj az tłumaczenie sie skonczy (pojawi sie plik .docx)
echo.
echo Folder projektu: %cd%
echo.
echo Nacisnij dowolny klawisz, aby zakonczyc...
pause >nul
