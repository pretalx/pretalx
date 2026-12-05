# Chạy lại các test case hộp trắng của U050 (TalkSlotViewSet.get_queryset) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U050.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U050_TalkSlotViewSet_get_queryset.py::test_talk_slot_get_queryset_list_orga_expanded_with_active_filter' `
    'Unit/bo_test_c2/test_U050_TalkSlotViewSet_get_queryset.py::test_talk_slot_get_queryset_list_public_unexpanded_filters_current_schedule' `
    'Unit/bo_test_c2/test_U050_TalkSlotViewSet_get_queryset.py::test_talk_slot_get_queryset_retrieve_expanded' `
    'Unit/bo_test_c2/test_U050_TalkSlotViewSet_get_queryset.py::test_talk_slot_get_queryset_returns_default_without_event'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U050 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
