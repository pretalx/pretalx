# Chạy lại các test case hộp trắng của U102 (ScheduleView.get) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U102.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U102_ScheduleView_get.py::test_schedule_view_get_delegates_to_super_for_export_html_or_fallback[False-application/octet-stream]' `
    'Unit/bo_test_c2/test_U102_ScheduleView_get.py::test_schedule_view_get_delegates_to_super_for_export_html_or_fallback[False-text/html]' `
    'Unit/bo_test_c2/test_U102_ScheduleView_get.py::test_schedule_view_get_redirects_for_export_accept_headers[application/json-https://example.com/schedule.json]' `
    'Unit/bo_test_c2/test_U102_ScheduleView_get.py::test_schedule_view_get_returns_text_for_empty_wildcard_or_plain_accept[ */* ]' `
    'Unit/bo_test_c2/test_U102_ScheduleView_get.py::test_schedule_view_get_returns_text_for_empty_wildcard_or_plain_accept[text/plain]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U102 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
