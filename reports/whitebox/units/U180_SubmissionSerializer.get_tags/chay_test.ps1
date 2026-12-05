# Chạy lại các test case hộp trắng của U180 (SubmissionSerializer.get_tags) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U180.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U180_SubmissionSerializer_get_tags.py::test_submission_serializer_get_tags_returns_pks[False-expected_pks1]' `
    'Unit/bo_test_c2/test_U180_SubmissionSerializer_get_tags.py::test_submission_serializer_get_tags_uses_expanded_serializer'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U180 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
