# Chạy lại các test case hộp trắng của U053 (EventDashboardView.get_attention_items) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U053.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_orga_views_dashboard_units.py::test_get_attention_items_all_branches_active[type-/cfp/types/]' `
    'Unit/whitebox/test_orga_views_dashboard_units.py::test_get_attention_items_empty_when_all_clear' `
    'Unit/whitebox/test_orga_views_dashboard_units.py::test_get_attention_items_all_branches_active[track-/cfp/tracks/]' `
    'Unit/whitebox/test_orga_views_dashboard_units.py::test_get_attention_items_skips_outbox_without_permission'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U053 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
