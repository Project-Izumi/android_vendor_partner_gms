Project Izumi microG integration for Android 11 / d2vzw and ocean

Based on lineageos4microg/android_vendor_partner_gms at
b9107137de7b3afad5ca3234ddca71d86eb609c1. Upstream licenses and notices retained.

Izumi includes GmsCore, GsfProxy, FakeStore, F-Droid and Aurora Store.
Both stores are ordinary product apps and survive a factory reset. Use the
F-Droid distribution for updates to both apps to retain signer continuity.
Neither privileged installer nor Google Play Services is selected.

Both store APKs are GPL-3.0-or-later. See assets.lock.json for the source
repositories, APK URLs and signer fingerprints. Pins were checked against
the F-Droid signed entry.jar and index-v2.json on 2026-12-12.
Index SHA-256 8ea98bbafaa85778c6e37c24149830a19a31d38cb6cc2bca03a7cb5ddb164bcf

Before building, run from the Android tree:
python3 vendor/partner_gms/tools/fetch_apks.py --android-root .

APK URLs, SHA-256 hashes and signer certificates are pinned in assets.lock.json.
Preparation requires both the exact content hash and successful apksig
verification. The thin Java wrapper avoids Android 11 apksigner's CLI null
source-stamp crash; it never treats a failed signature as successful.
Negative checks rejected modified APK data and an incorrect signer certificate.

Sourcing build/envsetup.sh does not download apps. APK binaries are ignored by
Git and retain their upstream signing certificates. Runtime microG self-check,
location, push messaging and app compatibility require later device tests.

GmsCore and FakeStore must remain byte-identical to the upstream APKs.
The fetch tool prepares the compressed GmsCore JNI libraries under the
ignored GmsCore/native directory after verifying the APK signer and hash.
The build installs the native libraries beside GmsCore for the target ABI.
Rerun the fetch tool after updating this checkout, even with cached APKs.
