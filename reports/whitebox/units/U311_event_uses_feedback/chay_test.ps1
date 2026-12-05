# Chạy lại các test case hộp trắng của U311 (event_uses_feedback) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U311.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U311_event_uses_feedback.py::test_event_uses_feedback_flag_branches[feedback-disabled]' `
    'Unit/bo_test_c2/test_U311_event_uses_feedback.py::test_event_uses_feedback_returns_false_without_event'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U311 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
