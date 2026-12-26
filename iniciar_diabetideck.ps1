$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

$direccion = [System.Net.IPAddress]::Loopback
$conexion = [Net.Sockets.TcpClient]::new()

try {
    $conexion.Connect($direccion, 8765)
    if ($conexion.Connected) {
        exit 0
    }
}
catch {
}
finally {
    $conexion.Dispose()
}

$python = Join-Path $root ".venv\Scripts\python.exe"
if (-not (Test-Path -LiteralPath $python)) {
    $python = "python.exe"
}

Start-Process -FilePath $python `
    -ArgumentList ('"{0}"' -f (Join-Path $root "dexcom_service.py")) `
    -WorkingDirectory $root `
    -WindowStyle Hidden
