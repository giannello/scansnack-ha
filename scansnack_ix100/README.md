# ScanSnack iX100

Use a Fujitsu ScanSnap iX100 from Home Assistant: feed sheets one by one and get one PDF per batch in
`/share/scans`.

- Inserting a sheet starts a batch; further sheets extend it.
- The Scan button, a configurable pause (20 seconds by default) or closing the lid finishes it.
- Pages without colour content are saved as grayscale; `auto`, `color` and `gray` modes are available.
- No ScanSnap Home and no MQTT: the app talks to the scanner over Wi-Fi and writes ordinary PDFs.

## Before you start

The iX100 must have been paired once with ScanSnap Home on a computer. Copy `host_id`, `host_mac` and
`host_port` from that computer's `~/.config/scansnap-bridge/ix100.json` into the app options; the app
then creates its own identity file. ScanSnap Home does not need to run.

The scanner and Home Assistant must be on the same local network. The app uses the host network for
UDP discovery and scanner notifications.

## Configure

- **Output folder** – default `/share/scans`.
- **Colour mode** – `auto` by default.
- **Page wait** – default 20 seconds.
- **Scanner IP** – optional, if discovery is unreliable.

See the **Documentation** tab for every option and for troubleshooting.

This is an experimental release. The scanning engine was validated against a live iX100; button and
lid-close notifications still need validation on Home Assistant OS.
