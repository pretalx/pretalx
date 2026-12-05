# Chạy lại các test case hộp trắng của U157 (task_cleanup_file) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U157.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U157_task_cleanup_file.py::test_task_cleanup_file_deletes_existing_unreferenced_file[True]' `
    'Unit/bo_test_c2/test_U157_task_cleanup_file.py::test_task_cleanup_file_skips_missing_and_logs_delete_error' `
    'Unit/bo_test_c2/test_U157_task_cleanup_file.py::test_task_cleanup_file_keeps_file_still_referenced' `
    'Unit/bo_test_c2/test_U157_task_cleanup_file.py::test_task_cleanup_file_returns_for_unknown_model'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U157 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
