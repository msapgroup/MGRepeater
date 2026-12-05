# MGRepeater

Universal GMRS repeater management for Raspberry Pi. Powered By: MSAPGROUPLLC.

## First milestone
Simulation-only web console. No RF transmission or GPIO access is implemented. Radio profiles are configuration labels, not verified wiring or compatibility claims.

## Start
On Raspberry Pi OS with Python 3.9 or later:

```sh
git clone https://github.com/msapgroup/MGRepeater.git
cd MGRepeater
python3 -m unittest discover -v
python3 app.py
```
Open http://127.0.0.1:8765 locally. For remote access use an SSH tunnel: `ssh -L 8765:127.0.0.1:8765 pi@YOUR_PI_ADDRESS`. No application authentication yet; do not expose directly to a network.

## Roadmap
Independent RX/TX profiles, isolated USB audio and PTT, verified carrier detection, hardware watchdog and fail-safe timeout, audio DSP, station identification, configuration backup and authenticated administration. First bench target: two Radioddity GM-30 Pro radios with XLT 50 W duplexer. Other radios require verified accessory wiring and GMRS suitability. No network voice linking. Keep RPT-2K as backup.
