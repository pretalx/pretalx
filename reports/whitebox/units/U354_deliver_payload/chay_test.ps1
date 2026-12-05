# Chạy lại các test case hộp trắng của U354 (deliver_payload) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U354.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U354_deliver_payload.py::test_deliver_payload_builds_and_sends_message' `
    'Unit/bo_test_c2/test_U354_deliver_payload.py::test_deliver_payload_noops_when_filtered_empty'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U354 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
