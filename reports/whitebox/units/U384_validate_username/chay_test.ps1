# Chạy lại các test case hộp trắng của U384 (validate_username) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U384.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U384_validate_username.py::test_validate_username_accepts_plain_text_and_single_angle_brackets[Alice <Bob>]' `
    'Unit/bo_test_c2/test_U384_validate_username.py::test_validate_username_rejects_html_or_markdown'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U384 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
