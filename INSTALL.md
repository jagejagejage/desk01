# Fresh installation

These instructions are for a dedicated Raspberry Pi. Do not run them on an existing working DESK//01 just to update its repository. No changes to existing installations are needed.

1. With power disconnected, fit the compatible original PiFace Digital onto the Pi's GPIO header. Use a suitable power supply and already-prepared Raspberry Pi OS Lite SD card. Connect Ethernet and SSH or attach a keyboard and display for initial configuration.
2. Enable SPI and reboot:

   ```bash
   sudo raspi-config nonint do_spi 0
   sudo reboot
   ```

3. Reconnect, check that `/dev/spidev0.0` and `/dev/spidev0.1` exist, and make sure your user can access SPI (typically membership in the `spi` group). Install Python's venv support if missing (`sudo apt install python3-venv`).
4. Place the extracted project in `~/desk01` (the directory must contain `timer.py`). Run:

   ```bash
   cd ~/desk01
   python3 -m venv .venv
   .venv/bin/pip install -r requirements.txt
   .venv/bin/python -u timer.py --test
   ```

   Test mode substitutes seconds for minutes. Press and release a preset; verify the progress and completion animations. Stop with Ctrl+C. The device must not already have another timer service running; never run two processes that control the same PiFace. Holding the shutdown combination while running manually exits the script with status 42, but does not power off without the service configuration.

5. For automatic startup, inspect the two service templates in `systemd/`. The service expects a conventional home directory `/home/YOUR_USERNAME/desk01`. Replace the placeholder with your actual Linux username and verify all paths match your setup before proceeding. Install the templates only if you accept that the shutdown gesture will power off this dedicated Pi:

   ```bash
   cd ~/desk01
   sed "s/YOUR_USERNAME/$(id -un)/g" systemd/desk01.service | sudo tee /etc/systemd/system/desk01.service >/dev/null
   sudo mkdir -p /etc/systemd/system/desk01.service.d
   sudo install -m 644 systemd/power.conf /etc/systemd/system/desk01.service.d/power.conf
   sudo systemctl daemon-reload
   sudo systemctl enable --now desk01
   systemctl status desk01 --no-pager
   ```

6. Verify the startup animation, a real timer, and the shutdown behavior before disconnecting setup cables. Wait for the system to halt before removing power.

## Troubleshooting

- Missing SPI device: verify the SPI setting and reboot.
- SPI permission denied: inspect group memberships and device permissions; log out and back in after group changes.
- Service not running: inspect `journalctl -u desk01 -n 50 --no-pager` and confirm the username, virtual environment and file paths.
- Slow startup: allow the original Pi sufficient time to boot; do not unplug it while the SD card is active.
- Buttons or lights differ: verify board revision and button mapping before altering the program.

The reconstructed source has not yet been compared to the original running file. Keep a copy of the working system untouched.
