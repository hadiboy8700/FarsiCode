[app]
title = فارسی‌کُد
package.name = farsicode
package.domain = org.farsicode
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,fa,txt
version = 1.0.0
requirements = python3,kivy==2.3.1,arabic-reshaper,python-bidi
orientation = portrait
fullscreen = 0

[buildozer]
log_level = 2
warn_on_root = 1

android.permissions =
android.api = 35
android.minapi = 23
android.ndk = 27b
android.archs = arm64-v8a
android.accept_sdk_license = True
icon.filename = %(source.dir)s/icon.png
