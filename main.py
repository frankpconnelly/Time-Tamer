from src.gui.guiMainWindow import TimeTamerGUI

# cd C:\AppDevelopment\TimeTamer
# python -m venv .venv
# .venv\Scripts\activate <---- activate the environment first.

# pyinstaller --windowed --add-data "src;src" --icon=C:\AppDevelopment\TimeTamer\src\gui\ttlogo.png main.py


if __name__ == "__main__":
    app = TimeTamerGUI()
    app.run()