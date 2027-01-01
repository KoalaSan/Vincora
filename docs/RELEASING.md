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

The independent [unsigned production workflow](https://github.com/KoalaSan/Vincora/actions/workflows/validate-production.yml) verifies the release variant with production package, version, launcher, SDK declarations, lint and tests, rejects debuggable or unexpectedly signed builds, and emits an artifact explicitly named `Vincora-<version>-UNSIGNED.apk`. This is a build-validation result only, not an installer or update. The candidate workflow rebuilds with the same release-mode checks and signs only after the persistent key and certificate pin are configured.

A debug APK is **not** a production update. Sign the release APK with a dedicated, securely stored production signing key, never the default debug key. Keep the same signing identity on each release. Do not publish keystores, passphrases or signing configuration containing secrets. Validate the final signed file with `apksigner verify --print-certs`, inspect its manifest `applicationId`, `versionCode`, and `versionName`, and test installing it as an update on a device with the previous production APK, checking contacts access, settings, widgets, import/export, and update rejection behavior.

## Manual signed candidate (no publication)

The `.github/workflows/release-candidate.yml` workflow runs only on explicit dispatch on the `main` branch in `KoalaSan/Vincora`. Its GitHub token is read-only. It does not create, edit or publish a Release. It prepares a candidate APK, `update.json` and the public certificate verification output as a reviewable Actions artifact.

Before any signed candidate is created, the repository maintainer should configure the protected GitHub environment `vincora-release`, preferably with approval reviewers and branch restrictions. Keep a securely backed-up, dedicated production key for Vincora; an update must use the same certificate as the installed stable app. The workflow never generates a replacement or uses the debug key.

| Environment secret | Purpose |
|---|---|
| `VINCORA_KEYSTORE_BASE64` | Persistent production keystore encoded as base64. |
| `VINCORA_STORE_PASSWORD` | Keystore password. |
| `VINCORA_KEY_ALIAS` | Production signer alias. |
| `VINCORA_KEY_PASSWORD` | Key password. |

Set environment variable `VINCORA_SIGNER_SHA256` to the public SHA-256 certificate fingerprint of the chosen release signing identity, not a file hash. The verifier fails closed on a mismatch. Do not copy secret values into source, logs, chat or issue trackers. The temporary keystore is created with restrictive permissions in the runner's temp directory, used via environment-supplied passwords and removed when the step ends.

Dispatch the candidate workflow with the expected version tag and Android versionCode (currently `v0.1.0` and `6`). The workflow checks GitHub Releases before signing: an existing release tag is rejected and the versionCode must exceed the latest stable manifest. It also checks that the prior stable update metadata points to its own uploaded APK. On the first stable release the repository must have no existing stable releases. Repeat the check immediately before approving publication: `python3 scripts/check_release_monotonicity.py --tag v0.1.0 --version-code 6`. A stale candidate is not safe to publish. The workflow tests and lints the project, builds one unsigned release APK, aligns and signs it, verifies that its package is exactly `es.koalasan.vincora`, checks that it is not debuggable, verifies the signer fingerprint and SDK declarations, and computes the manifest hash after signing. The `es.koalasan.vincora.debug` package is rejected.

No signing configuration has been created by this source change. A successful CI debug build is not permission to publish a stable release. Download the signed candidate and validate the first installation and, on future versions, an update from the previous production APK using the same public certificate. Only after explicit release approval should a maintainer attach the verified candidate to a stable GitHub Release.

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
