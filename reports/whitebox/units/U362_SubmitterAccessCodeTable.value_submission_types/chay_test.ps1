# Chạy lại các test case hộp trắng của U362 (SubmitterAccessCodeTable.value_submission_types) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U362.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U362_SubmitterAccessCodeTable_value_submission_types.py::test_submitter_access_code_table_value_submission_types[submission_types0-expected0]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U362 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
