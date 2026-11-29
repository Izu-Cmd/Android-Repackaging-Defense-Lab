# Android Repackaging & Tampering Defense Lab

A defensive Android application-security mini-project for learning how APK packaging changes can affect app integrity and privacy. This lab focuses on **inspection, detection, and reporting**. It does not create backdoors or deploy payloads.

## Learning objectives
- Inspect APK ZIP structure and calculate cryptographic hashes.
- Review a decoded Android manifest (from APKTool) for permission and component changes.
- Compare two decoded manifest files and identify additions/removals.
- Produce a small, explainable static-analysis report.
- Understand why signing, trusted distribution, and integrity verification matter.

## Tools
- Python 3.9+
- APKTool (optional, for decoding APKs you are authorized to examine)
- Android SDK build tools (optional, for signature verification with `apksigner`)

## Quick start
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -e .
python -m apk_guard inspect samples/demo.apk
```

The included `samples/demo.apk` is deliberately **not an APK**. It's a small text fixture used by tests to exercise the archive/hash path; use a real APK you own or are authorized to inspect for an actual report.

## Manifest comparison
Decode two APKs you own/are authorized to inspect using APKTool:
```bash
apktool d -f app-original.apk -o original
apktool d -f app-modified.apk -o modified
python -m apk_guard compare original/AndroidManifest.xml modified/AndroidManifest.xml
```
The comparison parses decoded XML manifests and reports permission and package-name differences. APKTool-decoded XML is expected; Android's binary manifest is not parsed directly.

## APK archive inspection
```bash
python -m apk_guard inspect path/to/authorized.apk
```
This prints the SHA-256 hash, archive entries, and a basic structural check. It is not a malware detector and does not establish trustworthiness.

## Signature verification (optional)
Use Android SDK Build Tools:
```bash
apksigner verify --verbose --print-certs app.apk
```
Compare signer certificate details with a trusted release or developer-provided reference. A valid signature alone does not prove an app is safe.

## Safety & scope
- Analyze only APKs you own, have permission to test, or that are explicitly provided for security education.
- This project does not modify apps, inject code, generate payloads, or build persistence/backdoor functionality.
- Static checks are limited and can miss threats. Treat output as triage evidence, not a verdict.

## Tests
```bash
python -m pip install -e ".[dev]"
pytest
```

## License
MIT
