# Chạy lại các test case hộp trắng của U210 (task_process_image) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U210.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U210_task_process_image.py::test_task_process_image_logs_processing_errors[OSError]' `
    'Unit/bo_test_c2/test_U210_task_process_image.py::test_task_process_image_returns_when_image_missing_or_name_mismatch'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U210 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
