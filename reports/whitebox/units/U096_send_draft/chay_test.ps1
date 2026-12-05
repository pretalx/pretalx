# Chạy lại các test case hộp trắng của U096 (send_draft) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U096.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U096_send_draft.py::test_send_draft_dispatches_logs_and_fires_post_send_with_and_without_event' `
    'Unit/bo_test_c2/test_U096_send_draft.py::test_send_draft_returns_early_when_pre_send_already_set_sent_or_sending[2025-01-01T00:00:00Z-sent]' `
    'Unit/bo_test_c2/test_U096_send_draft.py::test_send_draft_rejects_already_sent_or_sending[sending]' `
    'Unit/bo_test_c2/test_U096_send_draft.py::test_send_draft_requires_persisted_mail' `
    'Unit/bo_test_c2/test_U096_send_draft.py::test_send_draft_returns_early_when_pre_send_marks_sent_without_updating_state'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U096 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
