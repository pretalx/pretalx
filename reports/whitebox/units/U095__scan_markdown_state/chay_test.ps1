# Chạy lại các test case hộp trắng của U095 (_scan_markdown_state) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U095.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U095_scan_markdown_state.py::test_scan_markdown_state[[label](https://example.com)-0-0]' `
    'Unit/bo_test_c2/test_U095_scan_markdown_state.py::test_scan_markdown_state[`code\nnext line-0-0]' `
    'Unit/bo_test_c2/test_U095_scan_markdown_state.py::test_scan_markdown_state[`code`-0-0]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U095 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
