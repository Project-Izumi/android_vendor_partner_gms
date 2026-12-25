#!/usr/bin/env python3
"""Acquire hash-pinned microG and store APKs and verify signatures for Android 11."""
import argparse
import hashlib
import zipfile
import json
from pathlib import Path
import subprocess

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--android-root', type=Path, required=True)
a = p.parse_args()
root = a.android_root.resolve()
vendor = Path(__file__).resolve().parent.parent
java = root / 'prebuilts/jdk/jdk11/linux-x86/bin/java'
jar = root / 'prebuilts/sdk/tools/linux/lib/apksigner.jar'
classes = vendor / '.verifier'
classes.mkdir(exist_ok=True)
subprocess.run([str(java.with_name('javac')), '-cp', str(jar), '-d', str(classes),
                str(vendor / 'tools/VerifyApk.java')], check=True)
results = []
for item in json.loads((vendor / 'assets.lock.json').read_text()):
    name = item['component']
    if name not in ('GmsCore', 'GsfProxy', 'FakeStore', 'FDroid', 'IzumiAuroraStore'):
        raise ValueError('Unexpected component in lockfile')
    target = vendor / 'prebuilts' / name / (name + '.apk')
    temporary = target.with_suffix('.apk.download')
    if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest() == item['sha256']:
        candidate = target
    else:
        subprocess.run(['curl', '--fail', '--location', '--retry', '3', '--silent',
                        '--show-error', '--output', str(temporary), item['url']], check=True)
        candidate = temporary
    if hashlib.sha256(candidate.read_bytes()).hexdigest() != item['sha256']:
        raise ValueError(name + ': SHA-256 mismatch')
    result = subprocess.run([str(java), '-cp', str(classes) + ':' + str(jar),
                             'VerifyApk', str(candidate), item['certificate_sha256']],
                            check=True, text=True, capture_output=True)
    if candidate != target:
        candidate.replace(target)
    if name == 'GmsCore':
        # Only extract the selected ABIs from the hash- and signer-verified APK.
        with zipfile.ZipFile(target) as apk:
            for abi in ('arm64-v8a', 'armeabi-v7a'):
                directory = target.parent / 'native' / abi
                directory.mkdir(parents=True, exist_ok=True)
                for member in apk.namelist():
                    path = Path(member)
                    if path.parent == Path('lib') / abi and path.suffix == '.so':
                        (directory / path.name).write_bytes(apk.read(member))
    results.append(dict(component=name, sha256=item['sha256'], verification=result.stdout))
    print(name + ': hash and signature verified', flush=True)
(vendor / 'verification.json').write_text(json.dumps(results, indent=2) + '\n')
