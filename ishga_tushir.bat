@echo off
chcp 65001 >nul
title Python Quiz - Yuklanmoqda...
color 0A

echo.
echo  ============================================
echo    PYTHON TEST TIZIMI - Tayyorlanmoqda...
echo  ============================================
echo.

REM Python borligini tekshirish
python --version >nul 2>&1
if %errorlevel% neq 0 (
    python3 --version >nul 2>&1
    if %errorlevel% neq 0 (
        color 0C
        echo  [XATO] Python topilmadi!
        echo.
        echo  Python o'rnatish uchun:
        echo  https://www.python.org/downloads/
        echo.
        echo  O'rnatishda "Add Python to PATH" belgisini qo'ying!
        echo.
        pause
        exit /b 1
    )
    set PYTHON=python3
) else (
    set PYTHON=python
)

echo  [OK] Python topildi
echo.

REM tkinter tekshirish
%PYTHON% -c "import tkinter" >nul 2>&1
if %errorlevel% neq 0 (
    color 0C
    echo  [XATO] tkinter topilmadi!
    echo.
    echo  Python-ni qayta o'rnating va "tcl/tk and IDLE"
    echo  opsiyasini tanlang.
    echo.
    pause
    exit /b 1
)
echo  [OK] tkinter topildi
echo.

REM quiz.py faylini topish
if not exist "%~dp0python_quiz.py" (
    color 0C
    echo  [XATO] python_quiz.py fayli topilmadi!
    echo  Iltimos, ikki faylni bir joyda saqlang:
    echo    - ishga_tushir.bat
    echo    - python_quiz.py
    echo.
    pause
    exit /b 1
)
echo  [OK] Quiz fayli topildi
echo.

echo  ============================================
echo    Dastur ishga tushirilmoqda...
echo  ============================================
echo.

%PYTHON% "%~dp0python_quiz.py"

if %errorlevel% neq 0 (
    color 0C
    echo.
    echo  [XATO] Dasturda xatolik yuz berdi.
    echo  Xatolik kodi: %errorlevel%
    pause
)
