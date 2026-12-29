# Megh-Mallar 🌦️

**A simple CLImate application**

Megh-Mallar is a lightweight Python command-line weather application that fetches current weather information directly from OpenWeather in your terminal.

## Features

- Fetch current weather conditions, temperature (°C), and atmospheric pressure (hPa).
- Pass a city name directly as a command-line argument or enter it interactively.
- Compact `--oneline` (`-o`) output mode for quick glances.
- Supports `OPENWEATHER_API_KEY` environment variable with `keys/openweather.txt` fallback.
- Clear error messages for missing API keys, empty city names, network failures, and HTTP errors (401/404).
- TTY-aware terminal clearing (skipped in `--oneline` mode and when piped/redirected).
- Available via both `megh-mallar` and `megh` commands.

## Installation

Install from PyPI (requires Python `>=3.10`):

```bash
pip install megh-mallar
```

## Setup

Megh-Mallar requires an [OpenWeather](https://openweathermap.org/api) API key.

**Option 1 (Recommended):** Set the `OPENWEATHER_API_KEY` environment variable:

```bash
export OPENWEATHER_API_KEY="YOUR_OPENWEATHER_API_KEY"
```

**Option 2 (Fallback):** Create a `keys/openweather.txt` file in the directory where you run the command and paste your API key on the first line:

```bash
mkdir -p keys
echo "YOUR_OPENWEATHER_API_KEY" > keys/openweather.txt
```

## Usage

You can run the application using either `megh-mallar` or `megh`:

```bash
# Interactive mode (prompts for a city name)
megh-mallar

# Pass a city directly
megh Kolkata

# One-line output
megh-mallar Kolkata --oneline
megh Kolkata -o
```

### Example Output

Standard mode:

```text
Weather for Kolkata
Weather:  Clouds
Temperature:  28.5 °C
Pressure:  1010 hPa
```

One-line mode (`-o` / `--oneline`):

```text
Kolkata | Clouds | 28.5°C | 1010 hPa
```

## Tech Stack

- Python (`>=3.10`)
- [Requests](https://requests.readthedocs.io/)

## Changelog

### Version 0.6.0
- Added `OPENWEATHER_API_KEY` environment variable support (with `keys/openweather.txt` fallback).
- Added error handling for network failures, HTTP errors (`401`, `404`, and others), empty city names, and missing API keys.
- Added early-exit guards in `main()` returning exit codes `0`, `1`, or `2`.
- Replaced `subprocess.run("clear", shell=True)` with a TTY-aware ANSI screen clear that skips clearing in `--oneline` mode and non-TTY pipes.

### Version 0.5.0
- Added optional positional `city` argument (falls back to interactive prompt if omitted).
- Added CLI script entrypoints: `megh-mallar` and `megh`.
- Lowered Python requirement to `>=3.10` and prepared package for PyPI.
- Switched OpenWeather requests to parameterized queries with a 10-second timeout.
- Capitalized city name in `--oneline` output.

### Version 0.4
- Added new weather output type, oneline.
- Misc. improvements.

### Version 0.3
- Refactored code.
- Changes to display of results.

### Version 0.2
- Added wind pressure.
- Added city name.

---

*Megh-Mallar — Weather at your fingertips.* 🌧️