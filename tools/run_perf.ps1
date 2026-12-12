param([switch]$Smoke)

$levels = @(1, 10, 30)
$reps = 3
$duration = "60s"
$outDir = "docs\perf"
if ($Smoke) { $levels = @(1); $reps = 1; $duration = "10s"; $outDir = "docs\perf_smoke" }

New-Item -ItemType Directory -Force -Path $outDir | Out-Null
$env:DATABASE_URL = "sqlite:///perf_project.db"

foreach ($users in $levels) {
    for ($rep = 1; $rep -le $reps; $rep++) {
        python tools\seed_perf_db.py | Out-Null
        $server = Start-Process python -ArgumentList "-m", "flask", "run", "--port", "5000" -PassThru -WindowStyle Hidden
        Start-Sleep -Seconds 4
        $prefix = "$outDir\u${users}_run${rep}"
        Write-Host "=== users=$users run=$rep ==="
        locust -f tools\locustfile.py --headless -u $users -r 10 -t $duration --host http://127.0.0.1:5000 --csv $prefix --only-summary
        Stop-Process -Id $server.Id -Force
        Start-Sleep -Seconds 2
    }
}
Remove-Item Env:\DATABASE_URL
