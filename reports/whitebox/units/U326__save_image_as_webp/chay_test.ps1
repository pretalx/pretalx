# Chạy lại các test case hộp trắng của U326 (_save_image_as_webp) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U326.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U326_save_image_as_webp.py::test_save_image_as_webp_commits_or_discards[newer.png-False-True]' `
    'Unit/bo_test_c2/test_U326_save_image_as_webp.py::test_save_image_as_webp_commits_or_discards[orig.png-True-False]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U326 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
