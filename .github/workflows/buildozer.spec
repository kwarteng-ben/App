[app]
title = Quote Generator
package.name = quotegenerator
package.domain = org.yourname

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf

version = 1.0
requirements = python3,kivy

orientation = portrait

android.api = 33
android.minapi = 21
android.sdk = 24
android.ndk = 25b
android.permissions = INTERNET
android.bootstrap = sdl2

[buildozer]
log_level = 2
