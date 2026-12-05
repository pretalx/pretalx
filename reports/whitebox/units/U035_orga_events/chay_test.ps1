# Chạy lại các test case hộp trắng của U035 (orga_events) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U035.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U035_orga_events.py::test_orga_events_creates_child_session_for_private_custom_domain_with_perm' `
    'Unit/bo_test_c2/test_U035_orga_events.py::test_orga_events_populates_event_nav_and_skips_child_session_without_custom_domain' `
    'Unit/bo_test_c2/test_U035_orga_events.py::test_orga_events_collects_nav_global_without_event' `
    'Unit/bo_test_c2/test_U035_orga_events.py::test_orga_events_returns_empty_outside_orga_path' `
    'Unit/bo_test_c2/test_U035_orga_events.py::test_orga_events_returns_settings_only_when_unauthenticated' `
    'Unit/bo_test_c2/test_U035_orga_events.py::test_orga_events_reuses_existing_child_session_when_store_has_key'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U035 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
