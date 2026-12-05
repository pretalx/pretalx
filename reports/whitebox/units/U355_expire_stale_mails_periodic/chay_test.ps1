# Chạy lại các test case hộp trắng của U355 (expire_stale_mails_periodic) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U355.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U355_expire_stale_mails_periodic.py::test_expire_stale_mails_periodic_logs_only_when_nonzero[0]' `
    'Unit/bo_test_c2/test_U355_expire_stale_mails_periodic.py::test_expire_stale_mails_periodic_logs_only_when_nonzero[3]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U355 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
