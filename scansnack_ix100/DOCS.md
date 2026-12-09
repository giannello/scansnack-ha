# ScanSnack iX100

Scan documents on a Fujitsu ScanSnap iX100 over Wi-Fi and save every manually fed batch as a single
PDF. The app reserves the scanner, waits for paper or the Scan button, and writes the result to
`/share/scans` by default.

This app is the scanning engine of [ScanSnack](https://github.com/giannello/scansnack) packaged for
Home Assistant. It does not use MQTT and creates no entities; it is only an app-store entry.

> **Stage: experimental.** Discovery, reservation, multi-page scans, colour detection and the PDF
> writer were validated against a live iX100 from a Mac. The Scan button and lid-close notifications
> are wired but still need validation on a Raspberry Pi; see *Troubleshooting*.

## Before you start

The scanner must have been paired with **ScanSnap Home on a computer once**. That pairing stores a
host identity in the scanner and in `ix100.json` on the computer. The app reuses that identity;
ScanSnap Home itself does not need to run on the Pi (and must not run while this app scans).

You need three values from the paired computer:

| Value | Example | Where it comes from |
| --- | --- | --- |
| `host_id` | `36017202ed400000` | `host_id` in `ix100.json` |
| `host_mac` | `42b1d474ef89` | `mac` in `ix100.json` |
| `host_port` | `55265` | `host_port` in `ix100.json` (55265 when absent) |

`ix100.json` is created by ScanSnack at `~/.config/scansnap-bridge/ix100.json` on the computer that
reserved the scanner. On macOS you can also read the values with:

```sh
cat ~/.config/scansnap-bridge/ix100.json
```

Paste `host_id` and `host_mac` into the app configuration. They are only used to write the identity
file the first time; an existing `identity_file` always wins.

## Network

The app runs on the host network (`host_network: true`). This is required because the protocol uses
UDP broadcast for discovery and the scanner sends button and power notifications to a UDP port on the
host. No TCP or UDP port is published to the outside; the ports are only used between the scanner and
the app on your local network.

The iX100 and Home Assistant must be on the same subnet. Guest Wi-Fi, client isolation and VLANs that
block broadcasts will break discovery; set `scanner_ip` in that case.

## Options

| Option | Default | Description |
| --- | --- | --- |
| `output_dir` | `/share/scans` | Folder for the PDFs. Use a path inside `/share`, `/media`, `/config` or `/data`; other paths disappear when the app is updated or restarted. |
| `scanner_ip` | *(empty)* | IP address of the iX100. Leave empty to discover it with a UDP broadcast. Set it when discovery is unreliable or the scanner has a fixed address. |
| `mode` | `auto` | `auto` keeps pages with colour content in colour and converts the others to grayscale. `color` and `gray` force one mode. |
| `page_wait` | `20` | Seconds to wait for the next sheet after a page before the batch is finished. Lower it to finish faster, raise it for slow feeding. Range 1–600. |
| `poll_interval` | `30` | Seconds between discovery/connection attempts while the scanner is off or unreachable. Range 1–3600. |
| `identity_file` | `/config/ix100.json` | Paired-host identity. `/config` is the app configuration folder, available on the host as `/addon_configs/scansnack_ix100/`. |
| `host_id` | *(empty)* | Paired host ID in hex. Used together with `host_mac` to create `identity_file` when it does not exist. |
| `host_mac` | *(empty)* | Paired host MAC in hex. The scanner derives the auth key from this MAC. |
| `host_port` | `55265` | UDP port for scanner notifications, from `ix100.json`. |

The app never overwrites an identity file that already exists. To start fresh, delete the file and
restart the app.

## Scanning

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

The colour decision is made per page on a reduced copy: pages with saturated colour content stay
RGB, pages with only black/grey content and slightly tinted paper become grayscale. This keeps text
pages small without turning real colour pages grey.

## Troubleshooting

Check the app log under **Settings → Apps → ScanSnack iX100 → Log** first.

**`Waiting for the paired-host identity at /config/ix100.json`**
: Set `host_id` and `host_mac` in the configuration, or copy `ix100.json` into
`/addon_configs/scansnack_ix100/`. Without the paired identity the scanner rejects the reservation.

**`No iX100 found; retrying`**
: Discovery uses UDP broadcast. Make sure the scanner is on, on the same subnet, and awake. Set
`scanner_ip` to skip discovery.

**`Scanner not reachable: …` or `Scan stopped: … connection closed`**
: The reservation was lost. Quit ScanSnap Home on every computer, make sure no other ScanSnack or
AirScan bridge is using the scanner, and restart the app. The iX100 accepts one reserved host at a
time.

**The Scan button does not finish the batch**
: The button notification arrives on UDP 53220/55265. Confirm `host_network: true` (it is set by
this app), that the Pi's firewall does not block UDP, and that the identity belongs to this host.
Paste a log with the button press and the selected `identity_file` in an issue.

**`Scan stopped: paper jam` after pressing Scan during a page**
: Pressing **Scan** makes the scanner stop that page immediately, so the sheet can stay in the feeder.
Remove it, then insert your sheets again. The app aborts that batch and saves no PDF, then logs
`Scan button: batch aborted, nothing was saved.`

**Closing the lid does not save the PDF**
: Same notification path as the button. Closing the lid also powers the scanner off; if the
notification is lost, the batch finishes when `page_wait` expires.

**No PDF appears in `/share/scans`**
: The log says `Saved N page(s) → …` for every successful batch. If that line is missing, check
`output_dir` and whether the folder is under a mounted share. `Saved 0 page(s)` does not happen: a
batch without pages writes nothing.

**The scanner scans the same sheet again after a restart**
: Move the sheet out and back in, or press **Scan**. Paper present at startup is deliberately not an
edge.

## Known limitations

- iX100 only, 300 dpi, simplex (one side), automatic page size. Other resolutions are rejected
  rather than guessed.
- One scanner per app instance. A different scanner needs different options and a restart.
- The app cannot pair itself with the scanner; the identity must come from a computer that already
  did.
- No OCR: the PDF contains the scanned JPEG pages, so text is not searchable.
- The power-off notification is the end of a batch, not a way to start one.
- The scanner must not be used by ScanSnap Home, another ScanSnack process or an AirScan bridge at
  the same time.

## Support

Open an issue at <https://github.com/giannello/scansnack-ha/issues> with the app log and the scanner
model. Do not paste `identity_file` contents or scanned documents.

## License

MIT. The bundled ScanSnack engine is also MIT licensed.
