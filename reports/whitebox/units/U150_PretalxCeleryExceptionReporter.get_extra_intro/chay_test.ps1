# Chạy lại các test case hộp trắng của U150 (PretalxCeleryExceptionReporter.get_extra_intro) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U150.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_exceptions_units.py::test_celery_exception_reporter_get_extra_intro[celery_args2-]' `
    'Unit/whitebox/test_common_exceptions_units.py::test_celery_exception_reporter_get_extra_intro[celery_args3-\nTask args: a, b\nTask kwargs: {''k'': ''v''}]' `
    'Unit/whitebox/test_common_exceptions_units.py::test_celery_exception_reporter_get_extra_intro[None-]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U150 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
