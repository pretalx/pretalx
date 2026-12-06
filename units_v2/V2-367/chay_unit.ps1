# Chạy kiểm thử tái lập cho V2-367 (SpeakerAvailabilityForm.__init__)
$ErrorActionPreference = 'Stop'
$root = Resolve-Path (Join-Path $PSScriptRoot '..\..')
$py = Join-Path $root '.venv\Scripts\python.exe'
Push-Location (Join-Path $root 'kiemthu_tests')
try {
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_hop_den/test_V2_367_SpeakerAvailabilityForm___init.py -v --no-cov
    $env:COVERAGE_FILE = '..\.wb_cache\.coverage_V2_367'
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_c2/test_V2_367_SpeakerAvailabilityForm___init.py -v --cov=pretalx --cov-branch --cov-context=test --cov-fail-under=0 --cov-report=term --cov-report=html:..\units_v2\V2-367\c2_html
    & $py ..\tools\check_unitv2_c2.py ..\.wb_cache\.coverage_V2_367 --unit V2-367
} finally {
    Pop-Location
}
