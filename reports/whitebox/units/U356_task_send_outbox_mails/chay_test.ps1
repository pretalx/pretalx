# Chạy lại các test case hộp trắng của U356 (task_send_outbox_mails) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U356.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U356_task_send_outbox_mails.py::test_task_send_outbox_mails_resolves_optional_requestor[99]' `
    'Unit/bo_test_c2/test_U356_task_send_outbox_mails.py::test_task_send_outbox_mails_resolves_optional_requestor[None]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U356 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
