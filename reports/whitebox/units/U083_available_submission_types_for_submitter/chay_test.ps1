# Chạy lại các test case hộp trắng của U083 (available_submission_types_for_submitter) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U083.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U083_available_submission_types_for_submitter.py::test_available_submission_types_for_submitter_deadlines_and_instance' `
    'Unit/bo_test_c2/test_U083_available_submission_types_for_submitter.py::test_available_submission_types_for_submitter_access_code_branches' `
    'Unit/bo_test_c2/test_U083_available_submission_types_for_submitter.py::test_available_submission_types_for_submitter_locked_instance'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U083 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
