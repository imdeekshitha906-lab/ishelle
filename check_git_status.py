#!/usr/bin/env python3
import subprocess
import os

os.chdir(r'C:\Users\imdee\ishelle')

with open(r'C:\Users\imdee\ishelle\git_status.txt', 'w') as f:
    f.write("=== Git Status ===\n")
    result = subprocess.run(['git', 'status'], capture_output=True, text=True)
    f.write(result.stdout)
    if result.stderr:
        f.write("\nSTDERR:\n" + result.stderr)

    f.write("\n\n=== Git Log (last 10 commits) ===\n")
    result = subprocess.run(['git', 'log', '--oneline', '-10'], capture_output=True, text=True)
    f.write(result.stdout)
    if result.stderr:
        f.write("\nSTDERR:\n" + result.stderr)
