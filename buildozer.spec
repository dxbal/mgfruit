[app]
title = MG Fruit
package.name = mgfruit
package.domain = com.lodesdev
source.dir = .
source.include_exts = py,mp3,png
version = 0.1.0
icon.filename = %(source.dir)s/icone.png
requirements = python3,pygame
orientation = landscape
fullscreen = 1
android.api = 36
android.minapi = 24
android.ndk = 28c
android.archs = arm64-v8a, armeabi-v7a
android.release_artifact = aab
android.accept_sdk_license = True
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
