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

Build from a checkout initialized with repo init --git-lfs. repo sync
retrieves the original signed APKs and both sets of GmsCore JNI libraries.
The application digests, upstream download URLs and certificate fingerprints
are in assets.lock.json. The native libraries are byte-for-byte copies of
the corresponding APK entries.

For an app update, edit assets.lock.json in this repository and update
the verified APK in vendor/partner_gms/prebuilts (the separate LFS
repository). For GmsCore also refresh GmsCore/native from the APK's
lib entries for armeabi-v7a and arm64-v8a. The module paths in this
repository are symlinks to those prebuilts. Check the new APK hash and
signer against the upstream release, then publish both revisions and pin
them in ocean.xml. tools/fetch_apks.py --android-root . automates the
download and verification for maintainers who choose to use it.
