# Chạy lại các test case hộp trắng của U183 (RequestRequire.validate_tag_count) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U183.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U183_RequestRequire_validate_tag_count.py::test_request_require_validate_tag_count_accepts_and_rejects'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U183 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
