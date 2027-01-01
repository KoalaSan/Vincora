# Vincora — release procedure

- Source repository: `KoalaSan/Vincora`, fork of [HKr Contacts](https://git.hnet.sh/hkr/contacts) with GPL-3.0 source and attribution preserved.
- Android app ID: `es.koalasan.vincora`. Namespace remains `sh.hnet.contacts`, preserving class references and Android contacts behavior. This package is independent from upstream HKr Contacts: both can coexist without a shared app-private database, while the Android system address book remains in its normal provider.
- First development version: `0.1.0`, Android `versionCode 6`. Increase `versionCode` for every accepted update, irrespective of the name shown to users.
- Contacts never enter the update request. Only the GitHub release metadata and the verified release APK are retrieved by the updater. Regular contact sync is handled by the system's chosen account apps.

## Build and verification

Use JDK 21, the committed Gradle wrapper, SDK Platform 37.2, and Build Tools 37.0.0. Do not silently downgrade compile or target SDK to bypass checks.

```sh
./gradlew testDebugUnitTest lintDebug assembleDebug
./gradlew assembleRelease
```

A debug APK is **not** a production update. Sign the release APK with a dedicated, securely stored production signing key, never the default debug key. Keep the same signing identity on each release. Do not publish keystores, passphrases or signing configuration containing secrets. Validate the final signed file with `apksigner verify --print-certs`, inspect its manifest `applicationId`, `versionCode`, and `versionName`, and test installing it as an update on a device with the previous production APK, checking contacts access, settings, widgets, import/export, and update rejection behavior.

For release tag `v0.1.0`, attach the signed APK and `update.json` as GitHub release assets. The metadata must describe the exact signed APK binary; compute the SHA-256 after signing. The updater uses the GitHub release API and confirms updates in Android’s installer. Sample structure (not valid production data):

```json
{
  "packageName": "es.koalasan.vincora",
  "versionCode": 6,
  "versionName": "0.1.0",
  "apkName": "Vincora-0.1.0.apk",
  "sha256": "<64 hex digits from sha256sum of the signed APK>"
}
```

Stable release only: do not advertise a draft, pre-release, unverified APK, or matching version from a different signature. The installer must request user confirmation and will reject unrelated signatures. The updater's own cache provider is separately restricted to `cache/suite-updates/`; vCard sharing remains restricted to `cache/share/`.

## Appearance

`SuitePalette.kt` reproduces the suite's shared fixed green/purple color roles, with System/Light/Dark/AMOLED preferences and optional Material You in Settings. Existing widget layout and account functionality are unchanged. Spanish covers all translatable Android strings and plurals; original English and Polish translations remain available. Resource names and format placeholders are checked against the source.

## Optional GitHub reports

Settings → Report a problem opens the suite report form. A crash summary is bounded and stored only in app-private preferences; exception messages, Logcat, contact records, account identifiers and typed content are excluded. The diagnostics checkbox defaults off. The user may clear local diagnostics, share the chosen text, or preview and open a GitHub issue draft. Public repositories may expose submitted issues. The user must choose to open GitHub and then submit the issue; there is no automatic upload.
