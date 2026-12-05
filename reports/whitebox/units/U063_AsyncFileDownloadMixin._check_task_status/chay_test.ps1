# Chạy lại các test case hộp trắng của U063 (AsyncFileDownloadMixin._check_task_status) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U063.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U063_AsyncFileDownloadMixin__check_task_status.py::test_check_task_status_non_htmx_branches' `
    'Unit/bo_test_c2/test_U063_AsyncFileDownloadMixin__check_task_status.py::test_check_task_status_htmx_branches[True-True-None-None-None-orga/includes/async_download.html#error]' `
    'Unit/bo_test_c2/test_U063_AsyncFileDownloadMixin__check_task_status.py::test_check_task_status_htmx_branches[False-False-None-None-None-orga/includes/async_download.html#waiting-spinner]' `
    'Unit/bo_test_c2/test_U063_AsyncFileDownloadMixin__check_task_status.py::test_check_task_status_htmx_branches[True-True-cf-1-cf_result0-None-orga/includes/async_download.html#success]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U063 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
