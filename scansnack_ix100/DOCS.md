# ScanSnack

Scan documents on a Fujitsu ScanSnap **iX100, iX500 or iX1500** over Wi-Fi and save each batch as a
single PDF. Choose the model with the `model` option. The app reserves the scanner, waits for paper or
the Scan button, and writes the result to `/share/scans` by default.

This app is the scanning engine of [ScanSnack](https://github.com/giannello/scansnack) packaged for
Home Assistant. It does not use MQTT and creates no entities; it is only an app-store entry.

> **Stage: experimental.** The iX100 path (discovery, reservation, manual-feed batches, colour
> detection, Scan button and PDF writer) is validated on a live scanner and Raspberry Pi. The iX500
> and iX1500 batch modes use the same engine but still need validation on real hardware; see
> *Troubleshooting* and *Known limitations*.

## Choose your model

| `model` | Feeding | One PDF per | Status |
| --- | --- | --- | --- |
| `ix100` (default) | Insert sheets one after another; `page_wait` ends the batch | batch (several sheets) | validated on hardware |
| `ix500` | ADF; the whole feeder is scanned | **Scan** press | experimental |
| `ix1500` | ADF; the whole feeder is scanned | **Scan** press | experimental |

The iX100 is the default so existing installations keep their behaviour after an update. Set `model`
together with the matching identity for the other two models.

## Before you start

The scanner must have been paired with **ScanSnap Home on a computer once**. That pairing stores a
host identity in the scanner and in a JSON file on the computer. The app reuses that identity;
ScanSnap Home itself does not need to run on the Pi (and must not run while this app scans).

| Model | Identity file from the paired computer | Default inside the app |
| --- | --- | --- |
| iX100 | `~/.config/scansnap-bridge/ix100.json` | `/config/ix100.json` |
| iX500 | `~/.config/scansnap-bridge/ix500.json` | `/config/ix500.json` |
| iX1500 | `~/.config/scansnap-bridge/identity.json` | `/config/identity.json` |

Copy the JSON file verbatim into `/addon_configs/scansnack_ix100/` under the name above. The app never
overwrites an identity file that already exists.

For an **iX100** you can also paste three values from `ix100.json` instead of copying the file:

| Value | Example | Where it comes from |
| --- | --- | --- |
| `host_id` | `36017202ed400000` | `host_id` in `ix100.json` |
| `host_mac` | `42b1d474ef89` | `mac` in `ix100.json` |
| `host_port` | `55265` | `host_port` in `ix100.json` (55265 when absent) |

On macOS you can read the values with:

```sh
cat ~/.config/scansnap-bridge/ix100.json
```

Paste `host_id` and `host_mac` into the app configuration. They are only used to write the identity
file the first time; an existing `identity_file` always wins. The iX500 also needs its Wi-Fi password
(`password`, default: last four digits of the serial). The iX1500 identity contains more fields, so
copy the whole file rather than pasting single values.

## Network

The app runs on the host network (`host_network: true`). This is required because the protocol uses
UDP broadcast for discovery and the scanner sends button and power notifications to a UDP port on the
host. No TCP or UDP port is published to the outside; the ports are only used between the scanner and
the app on your local network.

The scanner and Home Assistant must be on the same subnet. Guest Wi-Fi, client isolation and VLANs
that block broadcasts will break discovery; set `scanner_ip` in that case.

## Options

| Option | Default | Description |
| --- | --- | --- |
| `model` | `ix100` | `ix100`, `ix500` or `ix1500`. |
| `output_dir` | `/share/scans` | Folder for the PDFs. Use a path inside `/share`, `/media`, `/config` or `/data`; other paths disappear when the app is updated or restarted. |
| `scanner_ip` | *(empty)* | IP address of the scanner. Leave empty to discover it with a UDP broadcast. Set it when discovery is unreliable or the scanner has a fixed address. |
| `mode` | `auto` | On an iX100, `auto` keeps pages with colour content in colour and converts the others to grayscale. On the iX500/iX1500, `auto` behaves as `color` (no per-page detection in this batch mode). `color` and `gray` force one mode. |
| `dpi` | `300` | Scan resolution for the iX500/iX1500: 150, 200, 300 or 600. The iX100 always scans at 300 dpi. |
| `duplex` | `false` | Scan both sides on the iX500/iX1500. The iX100 is always simplex. |
| `page_wait` | `20` | iX100 only: seconds to wait for the next sheet after a page before the batch is finished. Lower it to finish faster, raise it for slow feeding. Range 1–600. |
| `poll_interval` | `30` | Seconds between discovery/connection attempts while the scanner is off or unreachable. Range 1–3600. |
| `identity_file` | *(model default)* | Paired-host identity. `/config` is the app configuration folder, available on the host as `/addon_configs/scansnack_ix100/`. |
| `host_id` | *(empty)* | iX100 only: paired host ID in hex. Used together with `host_mac` to create `identity_file` when it does not exist. |
| `host_mac` | *(empty)* | iX100 only: paired host MAC in hex. The scanner derives the auth key from this MAC. |
| `host_port` | `55265` | iX100 only: UDP port for scanner notifications, from `ix100.json`. |
| `password` | *(empty)* | iX500 only: scanner Wi-Fi password. |
| `profile_id` | *(empty)* | iX1500 only: profile to select before scanning. Leave empty to let the app pick its own profile. |

The app never overwrites an identity file that already exists. To start fresh, delete the file and
restart the app.

## Scanning

### iX100 (manual feed)

1. Power on the iX100 and open the feeder.
2. Insert the first sheet. The batch starts and the sheet is pulled in and scanned. A sheet that was
   already in the feeder before the app found the scanner is picked up on its own.
3. Insert the next sheet within `page_wait` seconds. Repeat for as many pages as you need.
4. Finish the batch in one of three ways:
   - press **Scan** between two sheets: the pages scanned so far are saved;
   - wait `page_wait` seconds without inserting a sheet;
   - close the scanner lid / switch the scanner off.

   Pressing **Scan** while a page is still being scanned aborts the batch instead: the scanner stops
   that page, no PDF is written (not even for earlier pages), and you should remove the sheet if it
   stays in the feeder.
5. The pages scanned so far are written as one PDF and the app returns to *Ready*.

If a sheet is already in the feeder when the app connects to the scanner (for example you loaded it
before switching the scanner on), the app starts the batch by itself and logs `Paper loaded: starting a
batch.`. Paper that is still loaded when a batch ends does not start again by itself; press **Scan** or
remove and reinsert the sheet.

The log follows the batch step by step, which is the quickest way to check the setup:

```text
Found iX100-AF1HC14505 (ScanSnap iX100) at 192.168.178.36.
Paper loaded: starting a batch.
Page 1: color
Page 2: grayscale
No next sheet within 20 s: finishing the batch.
Saved 2 page(s) → /share/scans/scan-2026-12-08_14.31.05.pdf
```

A batch started from the feeder by inserting a sheet instead logs `Ready: insert paper or press Scan
(paper absent).` followed by the first `Page 1:` line. Instead of the timeout line you will see
`Scan button: finishing the batch.` or `Scanner switched off or lid closed: finishing the batch.`. If
none of these lines appears after a Scan press or after closing the lid, the scanner's notification did
not reach the app; see *Troubleshooting*.

### iX500 / iX1500 (ADF)

1. Power on the scanner.
2. Load the sheets. Nothing happens until you press **Scan** on the scanner.
3. Press **Scan** once. The app drains the whole feeder and writes one PDF.
4. Repeat: load sheets, press **Scan**, one PDF per feeder load.

The app logs `Scan button: starting a scan.`, one `Page N:` line per page, then
`Saved N page(s) → …`. If the feeder is empty on a press, it logs `No paper in the feeder.` and keeps
waiting. Pressing **Scan** again during a scan feeds a new batch once the current one finishes.

This experimental version also writes diagnostic lines: `Listening for scanner notices on UDP …` and
`Scanner notice: event 0x.., counter …` for every notice the scanner sends. They are normal and are
safe to include when reporting a problem.

If a batch is stopped from Home Assistant (app stop or restart), the pages collected so far are
saved before the app exits.

## Output

Files are named after the local time of the scan:

```text
/share/scans/scan-2026-12-08_14.31.05.pdf
/share/scans/scan-2026-12-08_14.31.05-2.pdf   # same second: collision suffix
```

A PDF is written to a temporary file and renamed into place, so a half-written file never appears
under the final name. Accesses through the Samba app or the **Media** folder see the PDFs as soon as
the batch is saved.

The colour decision is made per page on a reduced copy (iX100): pages with saturated colour content stay
RGB, pages with only black/grey content and slightly tinted paper become grayscale. This keeps text
pages small without turning real colour pages grey. On the iX500/iX1500 the `mode` option applies to
the whole job (`auto` behaves as `color`).

## Troubleshooting

Check the app log under **Settings → Apps → ScanSnack → Log** first.

**`Waiting for the paired-host identity …`**
: Copy the identity JSON for your model into `/addon_configs/scansnack_ix100/` (see *Before you start*),
or, for an iX100, set `host_id` and `host_mac`. Without the paired identity the scanner rejects the
reservation.

**`No iX100 found; retrying` / `No iX500 found; retrying`**
: Discovery uses UDP broadcast. Make sure the scanner is on, on the same subnet, and awake. Set
`scanner_ip` to skip discovery. The message is logged once while the scanner stays off, not on every
retry.

**`Scanner not reachable: …` or `Scan stopped: … connection closed`**
: The reservation or registration was lost. Quit ScanSnap Home on every computer, make sure no other
ScanSnack or AirScan bridge is using the scanner, and restart the app. The scanner accepts one host at
a time.

**The Scan button does nothing (iX500/iX1500)**
: The button notification arrives on the host UDP port (55265 by default). Confirm `host_network: true`
(it is set by this app), that the Pi's firewall does not block UDP, and that the identity belongs to
this host. Paste a log with the button press and the selected `identity_file` in an issue.

**The Scan button does not finish the batch (iX100)**
: Same notification path. Closing the lid also ends the batch; if the notification is lost, the batch
finishes when `page_wait` expires.

**`Scan stopped: paper jam` after pressing Scan during a page (iX100)**
: Pressing **Scan** makes the scanner stop that page immediately, so the sheet can stay in the feeder.
Remove it, then insert your sheets again. The app aborts that batch and saves no PDF, then logs
`Scan button: batch aborted, nothing was saved.`

**No PDF appears in `/share/scans`**
: The log says `Saved N page(s) → …` for every successful batch. If that line is missing, check
`output_dir` and whether the folder is under a mounted share. A batch without pages writes nothing, so
an empty feeder also produces no PDF.

**The scanner scans the same sheet again after a restart**
: Move the sheet out and back in, or press **Scan**. Paper present at startup is deliberately not an
edge.

## Known limitations

- One scanner per app instance. A different scanner needs different options and a restart.
- The app cannot pair itself with the scanner; the identity must come from a computer that already
  did.
- **iX100:** 300 dpi, simplex, automatic page size. Other resolutions are rejected rather than guessed.
- **iX500/iX1500:** one PDF per **Scan** press (one ADF drain). The batch modes are experimental until
  validated on hardware; the existing ScanSnack test suite covers them with fakes only.
- **iX500:** grayscale is scanned in colour and converted on the Pi; the Wi-Fi password must match the
  scanner.
- **iX1500:** profiles are managed on the scanner; set `profile_id` only if you know which profile the
  app should use.
- No OCR: the PDF contains the scanned JPEG pages, so text is not searchable.
- The scanner must not be used by ScanSnap Home, another ScanSnack process or an AirScan bridge at
  the same time.

## Support

Open an issue at <https://github.com/giannello/scansnack-ha/issues> with the app log and the scanner
model. Do not paste `identity_file` contents or scanned documents.

## License

MIT. The bundled ScanSnack engine is also MIT licensed.
