param([string]$AuditModule = "scripts.windows_314_research_audit")
$ErrorActionPreference = "Stop"
$repo = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
Push-Location $repo
try {
    python -m PyInstaller --noconfirm --clean --noupx --onedir --windowed --name Daliuren-R1 --paths . --collect-data daliuren --collect-all tzdata scripts/desktop_entry.py
    if ($LASTEXITCODE -ne 0) { throw "PyInstaller failed: $LASTEXITCODE" }
    $bundle = Join-Path $repo "dist\Daliuren-R1"
    Copy-Item "docs\DESKTOP-WINDOWS-README-R1.txt" (Join-Path $bundle "README.txt")
    $manifest = Join-Path $bundle "BUILD-MANIFEST.txt"
    @("Git commit:", (git rev-parse HEAD), "Python:", (python --version), "Dependencies:") |
        Set-Content -Encoding UTF8 $manifest
    python -m pip freeze | Add-Content -Encoding UTF8 $manifest
    python -m $AuditModule --bundle $bundle
    if ($LASTEXITCODE -ne 0) { throw "Bundle notice/inventory audit failed: $LASTEXITCODE" }
    $zip = Join-Path $repo "dist\Daliuren-R1-windows-x64.zip"
    Compress-Archive -Path $bundle -DestinationPath $zip -Force
    $hash = (Get-FileHash -Algorithm SHA256 $zip).Hash.ToLowerInvariant()
    "$hash  Daliuren-R1-windows-x64.zip" | Set-Content -Encoding ASCII "$zip.sha256"
    if ($AuditModule -eq "scripts.windows_314_research_audit") {
        python -m scripts.verify_windows_zip --zip $zip --commit (git rev-parse HEAD)
        if ($LASTEXITCODE -ne 0) { throw "ZIP inventory verification failed: $LASTEXITCODE" }
    }
    # Test the actual extracted package outside the checkout, not Python source.
    $temp = Join-Path ([System.IO.Path]::GetTempPath()) ("dlr-" + [guid]::NewGuid().ToString())
    New-Item -ItemType Directory -Path $temp | Out-Null
    try {
        Expand-Archive -Path $zip -DestinationPath $temp
        $exe = Join-Path $temp "Daliuren-R1\Daliuren-R1.exe"
        $marker = Join-Path $temp "self-test.txt"
        $proc = Start-Process -FilePath $exe -ArgumentList @("--self-test", ('"' + $marker + '"')) -WorkingDirectory $temp -PassThru
        if (-not $proc.WaitForExit(120000)) {
            $proc.Kill()
            throw "Frozen EXE self-test timed out"
        }
        if (!(Test-Path $marker)) { throw "Frozen EXE failed to produce self-test result" }
        $result = Get-Content -Raw $marker
        Write-Host $result
        if ($proc.ExitCode -ne 0 -or $result.Trim() -ne "DLR_FROZEN_SELF_TEST_OK") {
            throw "Frozen EXE self-test failed: $($proc.ExitCode)"
        }
        Copy-Item $marker (Join-Path $repo "dist\frozen-self-test.txt")
    } finally {
        Remove-Item -Recurse -Force $temp
    }
} finally {
    Pop-Location
}
