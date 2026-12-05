# Chạy lại các test case hộp trắng của U235 (task_generate_thumbnails) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U235.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U235_task_generate_thumbnails.py::test_task_generate_thumbnails_creates_and_logs_errors' `
    'Unit/bo_test_c2/test_U235_task_generate_thumbnails.py::test_task_generate_thumbnails_returns_when_no_image'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U235 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
