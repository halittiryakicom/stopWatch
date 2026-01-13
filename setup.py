import sys
from cx_Freeze import setup, Executable

base = None
if sys.platform == "win32":
    base = "Win32GUI"

executables = [
    Executable("main.py", base=base, icon="kronometre.ico", target_name="Kronometre.exe")
]

setup(
    name="Kronometre",
    version="1.2",
    description="Kronometre",
    executables=executables
)
