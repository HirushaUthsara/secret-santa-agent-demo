# Every check that decides "done". Same steps as the CI quality, hidden-tests and e2e jobs.
# Run from the repo root: powershell -ExecutionPolicy Bypass -File scripts\check.ps1
$status = 0
Push-Location (Join-Path $PSScriptRoot "..\backend")
try {
    Write-Host "== Lint";   ruff check .;           if ($LASTEXITCODE -ne 0) { $status = 1 }
    Write-Host "== Format"; ruff format --check .;  if ($LASTEXITCODE -ne 0) { $status = 1 }
    Write-Host "== Types";  mypy app;               if ($LASTEXITCODE -ne 0) { $status = 1 }
    Write-Host "== Tests and coverage"
    python -m pytest -q --cov
    if ($LASTEXITCODE -eq 5) { Write-Host "No approved tests yet" }
    elseif ($LASTEXITCODE -ne 0) { $status = 1 }
    if ($env:HIDDEN_TESTS_DIR) {
        Write-Host "== Hidden tests from $env:HIDDEN_TESTS_DIR"
        python -m pytest -q -p no:cacheprovider $env:HIDDEN_TESTS_DIR
        if ($LASTEXITCODE -ne 0) { $status = 1 }
    }
    if ((Test-Path ..\frontend\package.json) -and (Test-Path ..\frontend\node_modules)) {
        Write-Host "== End-to-end"
        Push-Location ..\frontend
        npx playwright test
        if ($LASTEXITCODE -ne 0) { $status = 1 }
        Pop-Location
    }
} finally { Pop-Location }
if ($status -eq 0) { Write-Host "ALL CHECKS PASSED" } else { Write-Host "CHECKS FAILED" }
exit $status
