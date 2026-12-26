"""Day 4: print a safe local command-line practice guide."""

commands = [
    ("pwd", "Display the current directory in PowerShell / many shells"),
    ("Get-Location", "PowerShell command to display the current location"),
    ("Get-ChildItem", "List files and folders in the current directory"),
    ("Set-Location ..", "Move to the parent directory in PowerShell"),
    ("New-Item practice.txt -ItemType File", "Create an empty local file"),
    ("Get-Content practice.txt", "Display the contents of a local text file"),
    ("Clear-Host", "Clear the PowerShell terminal display"),
]

print("SAFE LOCAL COMMAND-LINE PRACTICE")
print("--------------------------------")
for command, purpose in commands:
    print(f"{command}\n  -> {purpose}\n")

print("Run commands one at a time in your own practice folder.")
print("Do not run commands you do not understand or commands that access systems without permission.")
