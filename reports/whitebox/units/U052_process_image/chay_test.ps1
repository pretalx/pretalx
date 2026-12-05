# Chạy lại các test case hộp trắng của U052 (process_image) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U052.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U052_process_image.py::test_process_image_deletes_unidentified_image_and_thumbnails' `
    'Unit/bo_test_c2/test_U052_process_image.py::test_process_image_rotates_exif_saves_webp_unlinks_and_creates_thumbnails' `
    'Unit/bo_test_c2/test_U052_process_image.py::test_process_image_returns_early_when_save_fails_and_skips_unlink_for_webp' `
    'Unit/bo_test_c2/test_U052_process_image.py::test_process_image_returns_when_unidentified_and_not_image_field'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U052 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
