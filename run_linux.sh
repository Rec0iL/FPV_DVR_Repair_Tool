#!/bin/bash

echo "========================================="
echo "      FPV DVR Repair GUI Launcher"
echo "========================================="
echo ""

# 1. Check for python3
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] python3 is not installed or not in your PATH!"
    echo "Please install Python 3 using your package manager."
    echo "Example (Ubuntu/Debian): sudo apt install python3 python3-pip python3-venv"
    echo "Example (Fedora/Nobara): sudo dnf install python3 python3-pip"
    echo ""
    read -p "Press Enter to exit..."
    exit 1
fi

echo "[OK] Python 3 is installed."

# 2. Check for pip
if ! command -v pip3 &> /dev/null && ! python3 -m pip --version &> /dev/null; then
    echo "[ERROR] pip3 is not installed!"
    echo "Please install pip using your package manager."
    echo "Example (Ubuntu/Debian): sudo apt install python3-pip"
    echo ""
    read -p "Press Enter to exit..."
    exit 1
fi

echo "[OK] pip is available."

# 3. Create a Virtual Environment (to avoid PEP 668 "externally managed environment" errors on modern Linux)
if [ ! -d "venv" ]; then
    echo ""
    echo "Setting up a Python virtual environment to install dependencies safely..."
    if ! python3 -m venv venv; then
        echo "[ERROR] Failed to create a virtual environment."
        echo "You might be missing the venv package."
        echo "Example (Ubuntu/Debian): sudo apt install python3-venv"
        read -p "Press Enter to exit..."
        exit 1
    fi
fi

# 4. Activate venv and install dependencies
source venv/bin/activate

echo ""
echo "Checking and installing required dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to install dependencies. Please check your internet connection."
    read -p "Press Enter to exit..."
    exit 1
fi

# 5. Launch the GUI
echo ""
echo "Launching the GUI..."
python repair_gui.py

if [ $? -ne 0 ]; then
    echo ""
    echo "[ERROR] The application crashed or encountered an error."
    read -p "Press Enter to exit..."
fi

# Deactivate venv after closing
deactivate
