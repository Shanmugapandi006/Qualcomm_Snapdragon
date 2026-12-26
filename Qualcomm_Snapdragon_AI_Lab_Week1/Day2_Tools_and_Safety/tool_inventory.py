"""Day 2: display a basic inventory of tools available on this computer."""

import platform
import shutil
import sys

print("QUALCOMM SNAPDRAGON AI LAB - TOOL CHECK")
print("---------------------------------------")
print("Operating system:", platform.platform())
print("Python version:", sys.version.split()[0])
print("Python executable:", sys.executable)

for command in ("git", "code", "powershell", "cmd"):
    path = shutil.which(command)
    print(f"{command}: {path if path else 'Not found on PATH'}")

print("\nThis script only checks command availability; it does not install software.")
