# Chạy lại các test case hộp trắng của U385 (User.get_initials) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U385.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U385_User_get_initials.py::test_user_get_initials[Ada Byron Lovelace-AB]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U385 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
