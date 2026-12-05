param(
    [string]$FlutterRoot = 'D:/Tools/flutter-3.47.8',
    [string]$FlutterCommand = '',
    [string]$JavaHome = 'D:/Tools/jdk25-microsoft/jdk-25.0.5.1+2',
    [string]$SigningDirectory = "$env:USERPROFILE/.android/rshop-release",
    [string]$CoordinatorClient = "$env:LOCALAPPDATA/Tools/llm-coordinator/bin/coordinator-client.exe",
    # Native Gradle gate admission: the receipt from `gradle build-prepare`.
    [Parameter(Mandatory)][string]$BuildTicket,
    [Parameter(Mandatory)][int]$BuildAttempt,
    [string]$ThreadName = ''
)
$ErrorActionPreference = 'Stop'
$previousJavaHome = $env:JAVA_HOME
$env:JAVA_HOME = $JavaHome
if (!$FlutterCommand) { $FlutterCommand = Join-Path $FlutterRoot 'bin/flutter.bat' }
$projectRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$keyProperties = Join-Path $projectRoot 'android/key.properties'
if (Test-Path -LiteralPath $keyProperties) { throw 'android/key.properties already exists; refusing to overwrite it.' }
Push-Location $projectRoot
try {
    $flutterVersion = (& $FlutterCommand --version --machine | Out-String | ConvertFrom-Json)
    if ($LASTEXITCODE -ne 0) { throw 'Cannot inspect the selected Flutter SDK.' }
    if ([version]($flutterVersion.dartSdkVersion.Split(' ')[0]) -lt [version]'3.13.7') {
        throw 'Release requires Dart 3.13.7 or newer for the Android TLS certificate fix.'
    }
    $shaderSdkVersion = Get-Content -LiteralPath (Join-Path $FlutterRoot 'bin/cache/flutter.version.json') -Raw | ConvertFrom-Json
    if ($flutterVersion.frameworkRevision -ne $shaderSdkVersion.frameworkRevision) {
        throw 'FlutterCommand and FlutterRoot must select the same SDK for shader and APK compilation.'
    }
    # S12 local oracle builds may include owner-extracted assets. Public release
    # packaging must wait for S13's original-APK importer and asset-free manifest.
    if ((Get-Content -LiteralPath (Join-Path $projectRoot 'pubspec.yaml') -Raw) -match 'assets/socket_media/') {
        throw 'Public release blocked: remove bundled Socket resources and complete the S13 local APK importer first.'
    }
    & (Join-Path $PSScriptRoot 'build_media_shaders.ps1') -FlutterRoot $FlutterRoot
    # Official Flutter release preparation filters dev-only native plugins.
    # --config-only returns before Gradle execution; the actual build uses the gate.
    # Do not pass --no-pub: Flutter intentionally skips plugin regeneration then.
    & $FlutterCommand build apk --release --config-only --target-platform android-arm64
    if ($LASTEXITCODE -ne 0) { throw 'Flutter release preparation failed.' }
    $registrant = Join-Path $projectRoot 'android/app/src/main/java/io/flutter/plugins/GeneratedPluginRegistrant.java'
    if ((Get-Content -LiteralPath $registrant -Raw) -match 'IntegrationTestPlugin|FlutterNativeSplashPlugin') {
        throw 'Release registrant still contains dev-only plugins; no Gradle request submitted.'
    }
    . (Join-Path $PSScriptRoot 'release_signing.ps1') -SigningDirectory $SigningDirectory -LoadEnvironment
    # The native gate runs Gradle with the environment issued at build-prepare,
    # so signing reaches Gradle through the git-ignored key.properties instead.
    $esc = { param($v) $v.Replace('\', '\\').Replace(':', '\:').Replace('=', '\=') }
    @("storeFile=$(& $esc $env:RSHOP_RELEASE_STORE_FILE.Replace('\', '/'))",
      "storePassword=$(& $esc $env:RSHOP_RELEASE_STORE_PASSWORD)",
      "keyAlias=$env:RSHOP_RELEASE_KEY_ALIAS",
      "keyPassword=$(& $esc $env:RSHOP_RELEASE_KEY_PASSWORD)") |
        Set-Content -LiteralPath $keyProperties -Encoding ascii
    Remove-Item Env:/RSHOP_RELEASE_STORE_FILE, Env:/RSHOP_RELEASE_KEY_ALIAS, Env:/RSHOP_RELEASE_STORE_PASSWORD, Env:/RSHOP_RELEASE_KEY_PASSWORD
    $gateArguments = @('gradle', 'run', '--project', (Join-Path $projectRoot 'android'),
        '--build-ticket', $BuildTicket, '--build-attempt', "$BuildAttempt",
        '--owner-task', 'Verify and package signed G-Shop release')
    if ($ThreadName) { $gateArguments += @('--thread-name', $ThreadName) }
    $gateArguments += @('--', ':app:testReleaseUnitTest', ':patch-engine:testReleaseUnitTest', ':app:assembleRelease', '-Ptarget-platform=android-arm64')
    & $CoordinatorClient @gateArguments
    $buildExit = $LASTEXITCODE
} finally {
    Remove-Item -LiteralPath $keyProperties -ErrorAction SilentlyContinue
    Remove-Item Env:/RSHOP_RELEASE_STORE_FILE, Env:/RSHOP_RELEASE_KEY_ALIAS, Env:/RSHOP_RELEASE_STORE_PASSWORD, Env:/RSHOP_RELEASE_KEY_PASSWORD -ErrorAction SilentlyContinue
    $env:JAVA_HOME = $previousJavaHome
    Pop-Location
}
exit $buildExit
