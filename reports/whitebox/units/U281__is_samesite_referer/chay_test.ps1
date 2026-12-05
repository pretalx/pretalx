# Chạy lại các test case hộp trắng của U281 (_is_samesite_referer) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U281.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_views_redirect_units.py::test_is_samesite_referer_branches[/relative/path-False]' `
    'Unit/whitebox/test_common_views_redirect_units.py::test_is_samesite_referer_branches[None-False]' `
    'Unit/whitebox/test_common_views_redirect_units.py::test_is_samesite_referer_branches[http://evil.example/other/-False]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U281 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
