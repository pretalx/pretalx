# Chạy lại các test case hộp trắng của U274 (generate_script_tag) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U274.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_tt_vite_units.py::test_generate_script_tag_dev_mode' `
    'Unit/whitebox/test_common_tt_vite_units.py::test_generate_script_tag_static_mode'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U274 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
