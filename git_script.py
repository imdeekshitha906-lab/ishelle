#!/usr/bin/env python3
import subprocess
import os
import sys

os.chdir(r'C:\Users\imdee\ishelle')

output_lines = []
output_lines.append(f"Working directory: {os.getcwd()}\n")
output_lines.append(f"Python version: {sys.version}\n")
output_lines.append("\n=== Running git add ===\n")

try:
    result = subprocess.run(['git', 'add', 'app.py'], capture_output=True, text=True)
    output_lines.append(f"stdout: {result.stdout}\n")
    output_lines.append(f"stderr: {result.stderr}\n")
    output_lines.append(f"return code: {result.returncode}\n")
except Exception as e:
    output_lines.append(f"Error: {str(e)}\n")

output_lines.append("\n=== Running git commit ===\n")

try:
    result = subprocess.run(['git', 'commit', '-m', 'Fix: Complete working app.py with Gemini integration'], capture_output=True, text=True)
    output_lines.append(f"stdout: {result.stdout}\n")
    output_lines.append(f"stderr: {result.stderr}\n")
    output_lines.append(f"return code: {result.returncode}\n")
except Exception as e:
    output_lines.append(f"Error: {str(e)}\n")

output_lines.append("\n=== Running git push ===\n")

try:
    result = subprocess.run(['git', 'push', 'origin', 'main'], capture_output=True, text=True)
    output_lines.append(f"stdout: {result.stdout}\n")
    output_lines.append(f"stderr: {result.stderr}\n")
    output_lines.append(f"return code: {result.returncode}\n")
except Exception as e:
    output_lines.append(f"Error: {str(e)}\n")

output_lines.append("\n=== Verification: git log ===\n")

try:
    result = subprocess.run(['git', 'log', '--oneline', '-5'], capture_output=True, text=True)
    output_lines.append(f"stdout:\n{result.stdout}\n")
    output_lines.append(f"stderr: {result.stderr}\n")
    output_lines.append(f"return code: {result.returncode}\n")
except Exception as e:
    output_lines.append(f"Error: {str(e)}\n")

# Write output to file
with open(r'C:\Users\imdee\ishelle\git_output.txt', 'w') as f:
    f.writelines(output_lines)

# Also print to console
print(''.join(output_lines))
print("Output saved to: C:\\Users\\imdee\\ishelle\\git_output.txt")
