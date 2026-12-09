# Changelog

## 0.2.1 - 2026-12-09

### Changed

- Pinned ScanSnack to the commit with the iX1500 discovery retry.

### Fixed

- The iX1500 batch mode now retries discovery with `poll_interval` while the scanner is off, like the
  iX100 and iX500, instead of exiting when it is not found at startup.

## 0.2.0 - 2026-12-09

### Added

- The app can now drive an **iX500** or **iX1500** as well as an iX100. Choose the model with the new
  `model` option (default `ix100`). On the iX500/iX1500 the app writes one PDF per **Scan** press and
  drains the whole feeder in that job.
- New options `dpi` and `duplex` for the iX500/iX1500, `password` for an iX500, and `profile_id` for an
  iX1500.
- The iX500/iX1500 batch modes are experimental until they are validated on real hardware.

### Changed

- The app is now called **ScanSnack** (the internal slug stays `scansnack_ix100` so existing installs
  keep working). `mode: auto` behaves as `color` on the iX500/iX1500, because those models have no
  per-page colour detection in this batch mode.

## 0.1.9 - 2026-12-09

### Added

- `poll_interval` option (default 30 seconds, range 1–3600) to control how often the app retries
  discovery/connection while the scanner is off or unreachable.

## 0.1.8 - 2026-12-09

### Changed

- When the scanner is switched off or unreachable, the app logs it once and then stays quiet instead of
  repeating the same message every few seconds. It logs again when the scanner is reachable.

## 0.1.7 - 2026-12-09

### Changed

- Pressing **Scan** while a page is being scanned now aborts the whole batch: no PDF is written, not
  even for pages that were scanned before that one. The scanner stops the page at once and can leave
  its sheet in the feeder, so remove it before scanning again. Pressing **Scan** while the app waits
  for the next sheet still finishes the batch and saves the pages.

## 0.1.6 - 2026-12-09

### Fixed

- Pressing **Scan** while a page is being scanned no longer shows `Scan stopped: medium error 0x20`.
  The scanner stops that page at once and reports its stop condition; the app now treats it as your
  stop, keeps the pages it had already read, and ends the batch. If the stopped sheet is left in the
  feeder, remove it before scanning again, otherwise the next page reports a paper jam.

## 0.1.5 - 2026-12-08

### Fixed

- Pressing **Scan** while a page is still being scanned now finishes the batch after that page. Before,
  such a press was lost and the batch only ended at the page wait. This relies on the scanner keeping
  the press in its status until it is read, which still needs confirmation on a real scanner; if the
  press is lost, press **Scan** again while the log waits for the next sheet.

## 0.1.4 - 2026-12-08

### Added

- A sheet that is already in the feeder when the app connects to the scanner now starts the batch on
  its own, so you can load the paper before switching the scanner on. The log says
  `Paper loaded: starting a batch.` Paper that is still loaded when a batch ends still waits for
  **Scan**, so the last page is not fed twice.

## 0.1.3 - 2026-12-08

### Fixed

- Pressing **Scan** while the app waits for the next sheet now finishes the batch and saves the pages.
  The scanner does not send a notification for that press; the app reads it from the scanner status
  instead. Before, the batch ended only at the page wait.

### Changed

- The log no longer prints the scanner status while it waits for the next sheet.

## 0.1.2 - 2026-12-08

### Changed

- The log now shows the UDP notification ports the app listens on, every scanner notice it receives
  (with the event code), and the C2 status while it waits for the next sheet. This is a diagnostic build
  for the Scan button, which currently finishes a batch only when the app is idle.

## 0.1.1 - 2026-12-08

### Changed

- The app log now says which scanner was found, when the Scan button starts or finishes a batch, when
  closing the lid or switching the scanner off ends a batch, and when the page-wait timeout finishes
  it. This is meant to make the first setup on the Raspberry Pi easy to check.

## 0.1.0 - 2026-12-08

### Added

- First experimental release of the Home Assistant app around `scansnap ix100 watch`.
- One PDF per manual-feed batch: paper insertion or the Scan button starts a batch; the button, a
  configurable pause or closing the lid finishes it.
- Automatic colour/grayscale decision per page, with forced `color` and `gray` modes.
- Options for the output folder, scanner IP, identity file and paired-host identity values.
- Runs on the host network for UDP discovery and scanner notifications; maps the `share`, `media`
  and app-configuration folders.
