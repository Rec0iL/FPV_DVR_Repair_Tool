# FPV DVR Repair GUI

A modern graphical user interface for repairing corrupted video files (like FPV drone DVR recordings) using the `untrunc` tool.

## Features
- **CustomTkinter GUI**: A beautiful, dark-mode native interface.
- **Easy File Selection**: Browse for your healthy reference video and the corrupted video.
- **Real-time Output**: See the repair process in real-time within the app.
- **Advanced Options**: Toggle the `-s` flag to skip unknown sequences (crucial for heavily corrupted files).

## Installation

1. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```
2. Make sure the `untrunc` binary is in the same directory as the script (or available in your system path).
   *(Note: The `untrunc` binary for Linux is already included in this directory if you ran this with Antigravity!)*

## Usage

**For Windows Users:**
Simply double-click the `run_windows.bat` file. It will automatically check if Python is installed, download the required dependencies, and launch the GUI. If you don't have Python, it will give you download instructions!

**For Linux Users:**
Simply run the `run_linux.sh` script from your terminal:
```bash
./run_linux.sh
```
It will automatically check for Python, set up a virtual environment (to prevent package conflicts), download dependencies, and launch the GUI.

**For Mac Users:**
Run the GUI script via terminal:
```bash
python3 repair_gui.py
```

1. Click **Browse** next to "Healthy Reference Video" and select a working video file from the same camera/DVR.
2. Click **Browse** next to "Corrupted Video" and select the broken video file.
3. (Optional) Check "Skip unknown sequences (-s)" if your file is heavily corrupted or abruptly cut off.
4. Click **Repair Video** and wait for the process to complete.

The fixed video will be saved in the same directory as the corrupted video, usually named `<corrupted_file>_fixed.mov`.
