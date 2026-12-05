# Chạy lại các test case hộp trắng của U021 (ApiPermission._has_permission) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U021.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_token_event_reviewer_anonymisation_check[False-False-True]' `
    'Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_token_without_event_or_organiser_skips_scope_checks' `
    'Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_token_organiser_event_coverage[coverage0-False]' `
    'Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_without_permission_map_uses_model_perm' `
    'Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_token_endpoint_denied_returns_false' `
    'Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_token_event_not_in_limit_events_returns_false' `
    'Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_token_event_reviewer_anonymisation_check[True-False-False]' `
    'Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py::test_has_permission_token_organiser_event_coverage[coverage2-True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U021 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
