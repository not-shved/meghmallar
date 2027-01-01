# Megh-Mallar 🌦️

**A simple CLImate application**

Megh-Mallar is a lightweight Python command-line weather application that fetches current weather information directly from OpenWeather in your terminal.

## Features

- Fetch current weather conditions, temperature (°C), feels-like temperature (°C), humidity (%), wind speed (m/s), and atmospheric pressure (hPa).
- Pass a city name directly as a command-line argument or enter it interactively.
- Compact `--oneline` (`-o`) output mode including wind speed.
- Check the installed package version with `-v` / `--version`.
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
# Check version
megh --version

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
Feels like:  31.2 °C
Humidity:  74 %
Wind Speed:  3.1 m/s
```

One-line mode (`-o` / `--oneline`):

```text
Kolkata | Clouds | 28.5°C | 1010 hPa | 3.1 m/s
```

## Tech Stack

- Python (`>=3.10`)
- [Requests](https://requests.readthedocs.io/)

## Changelog

### Version 0.7.0
- Added `-v` / `--version` CLI flag using `importlib.metadata` (with `"unknown"` fallback).
- Added feels-like temperature, humidity, and wind speed to standard weather output.
- Added wind speed to `--oneline` output.
- Created `CHANGELOG.md` and moved historical release notes out of `README.md`.

For past releases, see [CHANGELOG.md](CHANGELOG.md).

---

*Megh-Mallar — Weather at your fingertips.* 🌧️