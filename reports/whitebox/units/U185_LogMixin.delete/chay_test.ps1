# Chạy lại các test case hộp trắng của U185 (LogMixin.delete) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U185.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_models_mixins_units.py::test_delete_logs_on_parent_when_enabled' `
    'Unit/whitebox/test_common_models_mixins_units.py::test_delete_skips_parent_logging_when_disabled_or_unconfigured[False-None-log_parent3]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U185 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
