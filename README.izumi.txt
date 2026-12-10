Project Izumi microG integration for Android 11 / d2vzw

Based on lineageos4microg/android_vendor_partner_gms at
b9107137de7b3afad5ca3234ddca71d86eb609c1. Upstream licenses and notices retained.

Izumi includes GmsCore, GsfProxy and FakeStore, without Google Play Services,
F-Droid, bundled su or runtime activation requirements. The product's explicit
PRODUCT_PACKAGES list selects these modules; they persist across factory reset.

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
