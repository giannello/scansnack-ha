# Changelog

## 0.1.0 - 2026-12-08

### Added

- First experimental release of the Home Assistant app around `scansnap ix100 watch`.
- One PDF per manual-feed batch: paper insertion or the Scan button starts a batch; the button, a
  configurable pause or closing the lid finishes it.
- Automatic colour/grayscale decision per page, with forced `color` and `gray` modes.
- Options for the output folder, scanner IP, identity file and paired-host identity values.
- Runs on the host network for UDP discovery and scanner notifications; maps the `share`, `media`
  and app-configuration folders.
