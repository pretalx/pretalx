# Chạy lại các test case hộp trắng của U182 (RequestRequire.get_help_text) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U182.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U182_RequestRequire_get_help_text.py::test_request_require_get_help_text[-5-10-chars-Please write between 5 and 10 characters.]' `
    'Unit/bo_test_c2/test_U182_RequestRequire_get_help_text.py::test_request_require_get_help_text[Base-None-None-chars-Base]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U182 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
