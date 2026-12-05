# Chạy lại các test case hộp trắng của U145 (_signup_capacity_warnings) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U145.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U145_signup_capacity_warnings.py::test_signup_capacity_warnings_branches[True-room5-True-None-None-0]' `
    'Unit/bo_test_c2/test_U145_signup_capacity_warnings.py::test_signup_capacity_warnings_branches[True-room4-True-False-20-0]' `
    'Unit/bo_test_c2/test_U145_signup_capacity_warnings.py::test_signup_capacity_warnings_branches[False-room0-True-None-20-0]' `
    'Unit/bo_test_c2/test_U145_signup_capacity_warnings.py::test_signup_capacity_warnings_branches[True-room7-False-True-20-1]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U145 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
