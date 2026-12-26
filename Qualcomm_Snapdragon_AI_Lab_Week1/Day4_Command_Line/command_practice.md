# Day 4 – Command-Line and File Navigation Practice

Use Windows PowerShell in your own project folder. Run one command at a time and observe the result.

| Command | Purpose |
|---|---|
| `Get-Location` | Show the current folder path |
| `Get-ChildItem` | List files and folders |
| `Set-Location ..` | Move to the parent folder |
| `Set-Location .\Day4_Command_Line` | Move into a subfolder (from the project root) |
| `New-Item practice.txt -ItemType File` | Create a local empty file |
| `Get-Content practice.txt` | Display the local file contents |
| `Clear-Host` | Clear the terminal display |

## Suggested practice sequence
```powershell
Get-Location
Get-ChildItem
New-Item practice.txt -ItemType File
Get-ChildItem
Set-Content practice.txt "My Week 1 command-line practice"
Get-Content practice.txt
```

Run the sequence from a practice folder inside this project. If `practice.txt` already exists, choose another filename or review it before overwriting it.

## Result record
- Commands successfully executed: [List actual commands]
- File created: [Name]
- Current directory observed: [Actual path]
- Error encountered, if any: [Describe]
- What I learned: [Describe]

Safety: practise only on your own files and folders. Do not use network scanning, privilege escalation, destructive commands or commands targeting another person's device or data.
