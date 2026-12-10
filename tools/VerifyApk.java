// Copyright 2026 Project Izumi. SPDX-License-Identifier: Apache-2.0
import com.android.apksig.ApkVerifier;
import java.io.File;
import java.security.MessageDigest;

/** Use apksig directly: Android 11's CLI crashes when a source stamp is absent. */
public final class VerifyApk {
    public static void main(String[] args) throws Exception {
        if (args.length != 2) throw new IllegalArgumentException("APK and expected SHA-256 certificate required");
        ApkVerifier.Result result = new ApkVerifier.Builder(new File(args[0]))
                .setMinCheckedPlatformVersion(30).build().verify();
        if (!result.isVerified() || result.containsErrors()
                || result.getSignerCertificates().size() != 1) {
            throw new SecurityException("APK signature verification failed: " + result.getErrors());
        }
        byte[] digest = MessageDigest.getInstance("SHA-256")
                .digest(result.getSignerCertificates().get(0).getEncoded());
        StringBuilder hex = new StringBuilder();
        for (byte b : digest) hex.append(String.format("%02x", b & 0xff));
        if (!hex.toString().equals(args[1])) throw new SecurityException("Unexpected APK signer");
        System.out.println("Verified APK signature; certificate SHA-256: " + hex);
    }
}
