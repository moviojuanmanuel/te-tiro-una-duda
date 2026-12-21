# Receptor temporal: guarda en disco UN archivo enviado por POST desde el navegador a http://localhost:8765/
# Se cierra solo al recibirlo o a los 180 s.
param([string]$Destino)
$l = New-Object System.Net.HttpListener
$l.Prefixes.Add('http://localhost:8765/')
$l.Start()
$fin = (Get-Date).AddSeconds(180)
$hecho = $false
while (-not $hecho -and (Get-Date) -lt $fin) {
  $t = $l.GetContextAsync()
  while (-not $t.Wait(1000)) { if ((Get-Date) -gt $fin) { break } }
  if (-not $t.IsCompleted) { break }
  $c = $t.Result
  $r = $c.Response
  $r.AddHeader('Access-Control-Allow-Origin','*')
  $r.AddHeader('Access-Control-Allow-Methods','POST, OPTIONS')
  $r.AddHeader('Access-Control-Allow-Headers','*')
  $r.AddHeader('Access-Control-Allow-Private-Network','true')
  if ($c.Request.HttpMethod -eq 'POST') {
    $fs = [System.IO.File]::Create($Destino)
    $c.Request.InputStream.CopyTo($fs)
    $fs.Close()
    $hecho = $true
  }
  $r.StatusCode = 200
  $r.Close()
}
$l.Stop()
