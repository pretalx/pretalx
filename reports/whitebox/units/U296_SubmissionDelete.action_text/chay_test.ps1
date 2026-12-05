# Chạy lại các test case hộp trắng của U296 (SubmissionDelete.action_text) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U296.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U296_SubmissionDelete_action_text.py::test_submission_delete_action_text[None-False]' `
    'Unit/bo_test_c2/test_U296_SubmissionDelete_action_text.py::test_submission_delete_action_text[current_slots2-True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U296 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
