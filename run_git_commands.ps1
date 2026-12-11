Set-Location -Path "C:\Users\imdee\ishelle"
Write-Host "Changed to directory: $(Get-Location)"
Write-Host ""

Write-Host "=== Running git add ==="
& git add app.py
if ($?) { Write-Host "git add succeeded" } else { Write-Host "git add failed" }
Write-Host ""

Write-Host "=== Running git commit ==="
& git commit -m "Fix: Complete working app.py with Gemini integration"
if ($?) { Write-Host "git commit succeeded" } else { Write-Host "git commit failed" }
Write-Host ""

Write-Host "=== Running git push ==="
& git push origin main
if ($?) { Write-Host "git push succeeded" } else { Write-Host "git push failed" }
Write-Host ""

Write-Host "All git commands completed!"
