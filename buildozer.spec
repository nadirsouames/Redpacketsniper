
[app]

title = RedPacket Sniper
package.name = redpacketsniper
package.domain = org.nadir

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 0.1


requirements = python3==3.13.16,hostpython3==3.13.16,kivy==2.3.1,requests,telethon==1.46.0,pyaes,rsa

p4a.branch = master

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,ACCESS_NETWORK_STATE,POST_NOTIFICATIONS

android.api = 35
android.minapi = 24
android.accept_sdk_license = True
android.archs = arm64-v8a

[buildozer]

log_level = 2
warn_on_root = 1
