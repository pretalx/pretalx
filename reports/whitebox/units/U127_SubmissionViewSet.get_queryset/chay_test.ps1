# Chạy lại các test case hộp trắng của U127 (SubmissionViewSet.get_queryset) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U127.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U127_SubmissionViewSet_get_queryset.py::test_submission_get_queryset_all_expansions_and_signup_annotation' `
    'Unit/bo_test_c2/test_U127_SubmissionViewSet_get_queryset.py::test_submission_get_queryset_minimal' `
    'Unit/bo_test_c2/test_U127_SubmissionViewSet_get_queryset.py::test_submission_get_queryset_returns_default_without_event' `
    'Unit/bo_test_c2/test_U127_SubmissionViewSet_get_queryset.py::test_submission_get_queryset_speakers_expanded_without_availabilities'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U127 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
