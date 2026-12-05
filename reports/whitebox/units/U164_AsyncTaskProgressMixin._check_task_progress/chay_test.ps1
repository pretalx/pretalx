# Chạy lại các test case hộp trắng của U164 (AsyncTaskProgressMixin._check_task_progress) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U164.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U164_AsyncTaskProgressMixin__check_task_progress.py::test_check_task_progress_ready_branches[False-False-/task-error/]' `
    'Unit/bo_test_c2/test_U164_AsyncTaskProgressMixin__check_task_progress.py::test_check_task_progress_running_branches[PENDING-None-False-orga/includes/async_task_waiting.html]' `
    'Unit/bo_test_c2/test_U164_AsyncTaskProgressMixin__check_task_progress.py::test_check_task_progress_ready_branches[True-True-/success/done/]' `
    'Unit/bo_test_c2/test_U164_AsyncTaskProgressMixin__check_task_progress.py::test_check_task_progress_running_branches[PROGRESS-info0-True-orga/includes/async_progress.html#progress]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U164 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
