# Chạy lại các test case hộp trắng của U170 (EventLive.post) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U170.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U170_EventLive_post.py::test_event_live_post_activate_success_with_extra_messages' `
    'Unit/bo_test_c2/test_U170_EventLive_post.py::test_event_live_post_deactivate_already_hidden' `
    'Unit/bo_test_c2/test_U170_EventLive_post.py::test_event_live_post_activate_already_public' `
    'Unit/bo_test_c2/test_U170_EventLive_post.py::test_event_live_post_deactivate_public_event'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U170 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
