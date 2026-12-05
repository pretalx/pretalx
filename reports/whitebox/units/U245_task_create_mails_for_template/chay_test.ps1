# Chạy lại các test case hộp trắng của U245 (task_create_mails_for_template) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U245.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U245_task_create_mails_for_template.py::test_task_create_mails_for_template_sends_and_logs_failures' `
    'Unit/bo_test_c2/test_U245_task_create_mails_for_template.py::test_task_create_mails_for_template_queues_without_sending'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U245 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
