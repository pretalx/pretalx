# Chạy lại các test case hộp trắng của U269 (CssField.has_changed) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U269.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U269_CssField_has_changed.py::test_css_field_has_changed_branches[False-None-data1-True]' `
    'Unit/bo_test_c2/test_U269_CssField_has_changed.py::test_css_field_has_changed_branches[True-None-data0-False]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U269 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
