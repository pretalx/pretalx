# Chạy lại các test case hộp trắng của U396 (CfP.tag_limits) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U396.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_models_cfp_units.py::test_cfp_tag_limits_falls_back_to_default_fields' `
    'Unit/whitebox/test_submission_models_cfp_units.py::test_cfp_tag_limits_uses_configured_tags_field'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U396 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
