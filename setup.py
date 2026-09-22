import sys
from cx_Freeze import setup, Executable

base = None
if sys.platform == "win32":
    base = "gui"  # "Win32GUI" is the legacy alias; cx_Freeze >= 7 wants "gui"

executables = [
    Executable("main.py", base=base, icon="kronometre.ico", target_name="Kronometre.exe")
]

setup(
    name="Kronometre",
    version="1.2",
    description="Kronometre",
    executables=executables
)
