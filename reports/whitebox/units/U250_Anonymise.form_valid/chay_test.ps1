# Chạy lại các test case hộp trắng của U250 (Anonymise.form_valid) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U250.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U250_Anonymise_form_valid.py::test_anonymise_form_valid_marks_anonymised_and_redirects_to_self' `
    'Unit/bo_test_c2/test_U250_Anonymise_form_valid.py::test_anonymise_form_valid_updates_and_redirects_to_next'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U250 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
