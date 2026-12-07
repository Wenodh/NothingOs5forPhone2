# Phone (2) compatibility checklist

Target device: Nothing Phone (2), codename `pong`.

This checklist is a test plan, not a claim that the current project build supports these features.

## Identity and prerequisites

- [ ] Confirm exact device model and codename.
- [ ] Confirm required stock firmware/vendor base.
- [ ] Confirm bootloader state and recovery compatibility.
- [ ] Confirm partition layout and slot/update strategy from trusted device documentation.

## Hardware and telephony

- [ ] Display, refresh rate, touch and auto-brightness
- [ ] Glyph Interface and notification lighting
- [ ] Main and ultra-wide cameras, video and flash
- [ ] Fingerprint and face unlock
- [ ] Proximity, ambient light, accelerometer, gyroscope and compass
- [ ] Speakers, microphones, wired/USB audio and Bluetooth audio
- [ ] Wi-Fi, hotspot, Bluetooth and NFC
- [ ] GPS and location
- [ ] SIM, mobile data, 4G/5G, VoLTE and VoWiFi with carrier verification
- [ ] USB data, charging and OTG
- [ ] Battery reporting, thermal controls and suspend/deep sleep

## Android experience

- [ ] Boot, setup wizard and encryption
- [ ] Notifications, quick settings and status bar
- [ ] Launcher, widgets, wallpapers, fonts and icons
- [ ] Settings and system UI
- [ ] Doze, background restrictions and battery life
- [ ] OTA/update and recovery behavior
- [ ] Play Integrity and banking-app compatibility (report results; do not promise passing)

## Release evidence

For each test, record build fingerprint, firmware base, test date, steps, result, logs where safe, and known limitations. Never publish personal identifiers, IMEI, phone numbers, account data or other private logs.