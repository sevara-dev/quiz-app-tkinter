#!/bin/bash

# Rang kodlari
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m' # Reset

clear
echo ""
echo -e "${CYAN} ============================================${NC}"
echo -e "${CYAN}   PYTHON TEST TIZIMI - Tayyorlanmoqda...${NC}"
echo -e "${CYAN} ============================================${NC}"
echo ""

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# Python borligini tekshirish
if command -v python3 &>/dev/null; then
    PYTHON=python3
elif command -v python &>/dev/null; then
    PYTHON=python
else
    echo -e "${RED} [XATO] Python topilmadi!${NC}"
    echo ""
    echo " O'rnatish uchun:"
    echo "   Ubuntu/Debian : sudo apt install python3"
    echo "   Fedora        : sudo dnf install python3"
    echo "   macOS         : brew install python3"
    echo ""
    read -p " Davom etish uchun Enter bosing..."
    exit 1
fi

echo -e "${GREEN} [OK] Python topildi: $($PYTHON --version)${NC}"
echo ""

# tkinter tekshirish
$PYTHON -c "import tkinter" 2>/dev/null
if [ $? -ne 0 ]; then
    echo -e "${YELLOW} [!] tkinter o'rnatilmoqda...${NC}"
    
    if command -v apt &>/dev/null; then
        sudo apt install -y python3-tk
    elif command -v dnf &>/dev/null; then
        sudo dnf install -y python3-tkinter
    elif command -v pacman &>/dev/null; then
        sudo pacman -S --noconfirm tk
    elif command -v brew &>/dev/null; then
        brew install python-tk
    else
        echo -e "${RED} [XATO] tkinter o'rnatib bo'lmadi.${NC}"
        echo " Qo'lda o'rnating: sudo apt install python3-tk"
        read -p " Davom etish uchun Enter bosing..."
        exit 1
    fi
    
    $PYTHON -c "import tkinter" 2>/dev/null
    if [ $? -ne 0 ]; then
        echo -e "${RED} [XATO] tkinter hali ham topilmadi!${NC}"
        read -p " Davom etish uchun Enter bosing..."
        exit 1
    fi
fi

echo -e "${GREEN} [OK] tkinter topildi${NC}"
echo ""

# python_quiz.py faylini topish
if [ ! -f "$SCRIPT_DIR/python_quiz.py" ]; then
    echo -e "${RED} [XATO] python_quiz.py fayli topilmadi!${NC}"
    echo " Iltimos, ikki faylni bir joyda saqlang:"
    echo "   - ishga_tushir.sh"
    echo "   - python_quiz.py"
    echo ""
    read -p " Davom etish uchun Enter bosing..."
    exit 1
fi

echo -e "${GREEN} [OK] Quiz fayli topildi${NC}"
echo ""
echo -e "${CYAN} ============================================${NC}"
echo -e "${CYAN}   Dastur ishga tushirilmoqda...${NC}"
echo -e "${CYAN} ============================================${NC}"
echo ""

$PYTHON "$SCRIPT_DIR/python_quiz.py"

if [ $? -ne 0 ]; then
    echo ""
    echo -e "${RED} [XATO] Dasturda xatolik yuz berdi.${NC}"
    read -p " Davom etish uchun Enter bosing..."
fi
