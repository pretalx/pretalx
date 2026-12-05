# Chạy lại các test case hộp trắng của U397 (SubmissionType.default_duration_display) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U397.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U397_SubmissionType_default_duration_display.py::test_submission_type_default_duration_display_empty_when_zero' `
    'Unit/bo_test_c2/test_U397_SubmissionType_default_duration_display.py::test_submission_type_default_duration_display_formats_duration'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U397 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
