# Chạy lại các test case hộp trắng của U314 (FeedbackWriteSerializer.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U314.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U314_FeedbackWriteSerializer___init.py::test_feedback_write_serializer_init_with_event_sets_querysets' `
    'Unit/bo_test_c2/test_U314_FeedbackWriteSerializer___init.py::test_feedback_write_serializer_init_without_event_keeps_empty_querysets'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U314 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
