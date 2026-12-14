[app]
title = MySimpleApp
package.name = mysimpleapp
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy

# Pin versions to avoid build mismatches in CI
android.api = 33
android.ndk = 25b
android.sdk = 24
android.buildtools = 30.0.3
android.use_aapt2 = True