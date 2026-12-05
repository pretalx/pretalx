# Chạy lại các test case hộp trắng của U246 (SubmissionValuesMixin.get_filter_options) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U246.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U246_SubmissionValuesMixin_get_filter_options.py::test_submission_values_mixin_get_filter_options[None-False-False]' `
    'Unit/bo_test_c2/test_U246_SubmissionValuesMixin_get_filter_options.py::test_submission_values_mixin_get_filter_options[user3-True-True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U246 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
