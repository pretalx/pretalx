# Chạy lại các test case hộp trắng của U237 (detect_markdown) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U237.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U010_change_row.py::test_change_row_localized_dict_diffs'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U237 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
