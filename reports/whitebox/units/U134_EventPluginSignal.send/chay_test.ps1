# Chạy lại các test case hộp trắng của U134 (EventPluginSignal.send) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U134.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U134_EventPluginSignal_send.py::test_send_populates_app_cache_filters_active_and_sorts_responses' `
    'Unit/bo_test_c2/test_U134_EventPluginSignal_send.py::test_send_raises_value_error_for_non_event_sender' `
    'Unit/bo_test_c2/test_U134_EventPluginSignal_send.py::test_send_returns_empty_when_no_receivers_or_no_receivers_cached'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U134 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
