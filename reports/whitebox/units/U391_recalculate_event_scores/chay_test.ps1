# Chạy lại các test case hộp trắng của U391 (recalculate_event_scores) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U391.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U391_recalculate_event_scores.py::test_recalculate_event_scores_updates_each_review'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U391 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
