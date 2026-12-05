# Chạy lại các test case hộp trắng của U105 (EventPluginSignal._is_active) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U105.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U105_EventPluginSignal__is_active.py::test_is_active_resolves_plugin_from_app_cache_by_parent_module' `
    'Unit/bo_test_c2/test_U105_EventPluginSignal__is_active.py::test_is_active_returns_false_when_sender_has_no_plugins_or_is_none' `
    'Unit/bo_test_c2/test_U105_EventPluginSignal__is_active.py::test_is_active_returns_true_for_core_module'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U105 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
