# Chạy lại các test case hộp trắng của U181 (FeedbackViewSet.get_queryset) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U181.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U181_FeedbackViewSet_get_queryset.py::test_feedback_get_queryset_with_all_expands' `
    'Unit/bo_test_c2/test_U181_FeedbackViewSet_get_queryset.py::test_feedback_get_queryset_without_expands' `
    'Unit/bo_test_c2/test_U181_FeedbackViewSet_get_queryset.py::test_feedback_get_queryset_returns_none_for_anonymous_user'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U181 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
