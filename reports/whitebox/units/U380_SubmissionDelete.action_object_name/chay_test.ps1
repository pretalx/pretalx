# Chạy lại các test case hộp trắng của U380 (SubmissionDelete.action_object_name) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U380.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U380_SubmissionDelete_action_object_name.py::test_submission_delete_action_object_name'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U380 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
