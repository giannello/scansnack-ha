# ScanSnack

Use a Fujitsu ScanSnap **iX100, iX500 or iX1500** from Home Assistant and get one PDF per batch in
`/share/scans`. Choose the model with the `model` option (default `ix100`).

iX100 (manual feed):

- Inserting a sheet starts a batch; further sheets extend it.
- The Scan button, a configurable pause (20 seconds by default) or closing the lid finishes it.
- Pages without colour content are saved as grayscale; `auto`, `color` and `gray` modes are available.

iX500 / iX1500 (ADF, experimental):

- Load the feeder and press **Scan**; the whole job is drained and saved as one PDF.
- `dpi`, `duplex` and `mode` are app options; `auto` behaves as `color`.

No ScanSnap Home and no MQTT: the app talks to the scanner over Wi-Fi and writes ordinary PDFs.

## Before you start

The scanner must have been paired once with ScanSnap Home on a computer. The app reuses that paired-host
identity; ScanSnap Home does not need to run.

- **iX100:** copy `host_id`, `host_mac` and `host_port` from the computer's
  `~/.config/scansnap-bridge/ix100.json` into the app options, or copy the file to
  `/addon_configs/scansnack_ix100/ix100.json`.
- **iX500:** copy `~/.config/scansnap-bridge/ix500.json` and set the `password` option.
- **iX1500:** copy `~/.config/scansnap-bridge/identity.json`.

The scanner and Home Assistant must be on the same local network. The app uses the host network for
UDP discovery and scanner notifications.

## Configure

- **Model** – `ix100` (default), `ix500` or `ix1500`.
- **Output folder** – default `/share/scans`.
- **Colour mode** – `auto` by default.
- **Page wait** – default 20 seconds (iX100).
- **Scanner IP** – optional, if discovery is unreliable.

See the **Documentation** tab for every option and for troubleshooting.

The iX100 path is validated on hardware. The iX500/iX1500 batch modes use the same engine but are
experimental until validated on a real scanner.
