# Chạy lại các test case hộp trắng của U004 (build_widget_data) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U004.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U004_build_widget_data.py::test_build_widget_data_full_branches' `
    'Unit/bo_test_c2/test_U004_build_widget_data.py::test_build_widget_data_defaults_and_no_avatar'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U004 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
