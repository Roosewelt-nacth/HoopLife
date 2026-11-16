# Builds the 3D intro shots from the Funko Ninja source, so every shot uses the same approved figure.
# The ninja section (materials, figure, ball, poses) is lifted from 03_Mascot/funko-ninja/HoopLife-Funko-Ninja.html.
$root = Split-Path $PSScriptRoot -Parent
$src = [IO.File]::ReadAllText("$root\03_Mascot\funko-ninja\HoopLife-Funko-Ninja.html")
$a = $src.IndexOf("  // ---------- materials ----------"); $b = $src.IndexOf("  // ---------- UI ----------")
if ($a -lt 0 -or $b -lt 0) { throw "ninja markers not found" }
$ninja = $src.Substring($a, $b - $a)
# the studio pieces the ninja code expects (lights and floor), so the shot can restyle them
$studio = @'
  var key = new THREE.DirectionalLight(0xfff0dc, 2.5); key.position.set(4, 7, 5); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.radius = 5; key.shadow.bias = -0.0003; key.shadow.normalBias = 0.02;
  Object.assign(key.shadow.camera, { left: -3, right: 3, top: 4, bottom: -1, near: 1, far: 30 }); scene.add(key);
  var rimL = new THREE.DirectionalLight(0x9cbcff, 1.5); rimL.position.set(-5, 4, -4); scene.add(rimL);
  var rimR = new THREE.DirectionalLight(0xffb09a, 0.9); rimR.position.set(5, 3, -4); scene.add(rimR);
  scene.add(new THREE.HemisphereLight(0xb8c4ff, 0x201c19, 0.12));
  var floor = new THREE.Mesh(new THREE.PlaneGeometry(4, 4), new THREE.ShadowMaterial({ opacity: 0.5 })); floor.rotation.x = -Math.PI / 2; scene.add(floor);
'@
Get-ChildItem "$PSScriptRoot\src" -Filter "shot*-template.html" | ForEach-Object {
  $t = [IO.File]::ReadAllText($_.FullName).Replace("/*NINJA*/", $studio + "`n" + $ninja)
  $out = Join-Path $PSScriptRoot ($_.BaseName -replace "-template", "") ; $out = "$out.html"
  [IO.File]::WriteAllText($out, $t, (New-Object Text.UTF8Encoding $false)); Write-Output "built $out"
}
