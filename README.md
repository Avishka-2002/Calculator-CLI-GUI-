# Python Calculator — GUI + CLI

Simple calculator project with both a command-line interface (CLI) and a modern Tkinter GUI.

## Features
- Basic arithmetic: add, subtract, multiply, divide
- Power (exponent) and remainder (modulo)
- Calculation history (view, copy, export, reuse)
- Modernized Tkinter GUI with keyboard support, hover/press effects and optional background image
- CLI functions retained in `src/Calculator.py`

## Requirements
- Python 3.8 or newer
- Tkinter (shipped with standard Python on Windows)
- Pillow (optional, recommended for background image support)

Install Pillow:
```powershell
pip install pillow
```

Note: `requirements.txt` lists general tools; Tkinter is not installed via pip.

## Files
- src/Calculator.py — core functions and CLI helpers
- src/gui.py — Tkinter GUI (recommended entry point for GUI mode)
- src/assets/bg.png — optional background image (add this file to enable background)
- requirements.txt — suggested tools (Pillow not listed; install manually if needed)

## Run the GUI (Windows / PowerShell)
Open PowerShell and run:
```powershell
cd "e:\Python Calcutalor\calculator-gui\src"
python gui.py
```

If you have a background image place it at:
- `e:\Python Calcutalor\calculator-gui\src\assets\bg.png`

## Run CLI
From the same `src` folder:
```powershell
python Calculator.py
```
(If the CLI loop was guarded by `if __name__ == "__main__":` — otherwise use the CLI as implemented.)

## Notes & Troubleshooting
- If the GUI does not show a background image, ensure Pillow is installed and `assets/bg.png` exists.
- Some repository folders may contain empty `.py` files (placeholders or scaffolding). Options:
  - Remove unused empty files.
  - Replace with a short comment (e.g., `# package marker`) or add `.gitkeep` to keep empty folders.
- To export history, use the Export button in the GUI; history saves as plain text.

## Contributing
- Fork, create a branch, make changes, open a pull request.
- Add tests under `tests/` and update `requirements.txt` if new packages are required.

## License
Add a LICENSE file (MIT recommended) and set license text in this repository before publishing.