# Chạy lại các test case hộp trắng của U031 (EventMiddleware.__call__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U031.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U031_EventMiddleware___call.py::test_call_orga_url_none_with_event_scope_and_exempt_cors' `
    'Unit/bo_test_c2/test_U031_EventMiddleware___call.py::test_call_plugin_visible_and_non_exempt_preserves_existing_cors' `
    'Unit/bo_test_c2/test_U031_EventMiddleware___call.py::test_call_orga_url_early_response_updates_csp' `
    'Unit/bo_test_c2/test_U031_EventMiddleware___call.py::test_call_plugin_visibility_check_raises_404_when_not_in_event_plugins' `
    'Unit/bo_test_c2/test_U031_EventMiddleware___call.py::test_call_returns_early_on_domain_redirect' `
    'Unit/bo_test_c2/test_U031_EventMiddleware___call.py::test_call_without_event_and_non_orga_calls_get_response_directly'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U031 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
