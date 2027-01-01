# Changelog

All notable changes to **Megh-Mallar** are documented in this file.

## Version 0.7.0
- Added `-v` / `--version` CLI flag using `importlib.metadata` (with `"unknown"` fallback).
- Added feels-like temperature, humidity, and wind speed to standard weather output.
- Added wind speed to `--oneline` output.
- Created `CHANGELOG.md` and moved historical release notes out of `README.md`.

## Version 0.6.0
- Added `OPENWEATHER_API_KEY` environment variable support (with `keys/openweather.txt` fallback).
- Added error handling for network failures, HTTP errors (`401`, `404`, and others), empty city names, and missing API keys.
- Added early-exit guards in `main()` returning exit codes `0`, `1`, or `2`.
- Replaced `subprocess.run("clear", shell=True)` with a TTY-aware ANSI screen clear that skips clearing in `--oneline` mode and non-TTY pipes.

## Version 0.5.0
- Added optional positional `city` argument (falls back to interactive prompt if omitted).
- Added CLI script entrypoints: `megh-mallar` and `megh`.
- Lowered Python requirement to `>=3.10` and prepared package for PyPI.
- Switched OpenWeather requests to parameterized queries with a 10-second timeout.
- Capitalized city name in `--oneline` output.

## Version 0.4
- Added new weather output type, oneline.
- Misc. improvements.

## Version 0.3
- Refactored code.
- Changes to display of results.

## Version 0.2
- Added wind pressure.
- Added city name.