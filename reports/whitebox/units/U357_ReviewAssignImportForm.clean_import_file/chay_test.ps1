# Chạy lại các test case hộp trắng của U357 (ReviewAssignImportForm.clean_import_file) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U357.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_orga_forms_review_units.py::test_review_assign_import_form_clean_import_file_rejects_invalid_json[bad_file0]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U357 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
