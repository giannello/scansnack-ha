# ScanSnack for Home Assistant

A Home Assistant app that turns a Fujitsu ScanSnap iX100 into a network scanner: feed pages one by one,
and every batch lands as a single PDF in a folder on your Home Assistant machine.

[![Open your Home Assistant instance and show the add app repository dialog with a specific repository URL pre-filled.](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fgiannello%2Fscansnack-ha)

## What it does

- Reserves the scanner over Wi-Fi and waits for paper. No ScanSnap Home on the Pi.
- Inserting a sheet starts a batch; further sheets extend it.
- The single Scan button, a configurable pause (20 seconds by default) or closing the lid ends the
  batch and saves the pages as one PDF.
- Pages without colour content are stored as grayscale; `auto`, `color` and `gray` modes.
- Output folder, scanner address and every other setting are app options.

## Requirements

- Home Assistant OS on `aarch64` (Raspberry Pi 4/5) or `amd64`, with the app running on the same
  network as the scanner.
- A ScanSnap iX100 that was paired once with ScanSnap Home on a computer. The app reuses that
  paired-host identity; ScanSnap Home itself does not need to run.
- No MQTT and no integration: this is only an app-store entry, as requested.

## Install

1. Add this repository to the Home Assistant app store with the badge above, or add
   `https://github.com/giannello/scansnack-ha` in **Settings → Apps → Install app → ⋮ → Repositories**.
2. Install **ScanSnack iX100** and paste the paired-host values (`host_id`, `host_mac`, `host_port`)
   from `ix100.json` into the configuration, or copy the file to
   `/addon_configs/scansnack_ix100/ix100.json`.
3. Start the app. Logs show `Ready: insert paper or press Scan`.

The app is published as a multi-architecture image (`ghcr.io/giannello/scansnack-ix100`), so
installs pull a ready image instead of building on the Pi.

## Documentation

See [scansnack_ix100/DOCS.md](scansnack_ix100/DOCS.md) for options, setup details and troubleshooting.

The scanning engine is [ScanSnack](https://github.com/giannello/scansnack), a Wi-Fi client for the
ScanSnap protocols. This repository only packages it for Home Assistant.

## License

MIT. See [LICENSE](LICENSE).
