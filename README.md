# li-cale

M5Stack Calendar Application.

## Features

- Display monthly calendar on M5Stack LCD screen
- Navigate between months and years using MatrixKeyboard
- Highlight current day with red underline
- Weekend days shown in orange

## File Structure

```
li/cale/calendar.py   # Main calendar application
```

## Controls

| Key | Action |
|-----|--------|
| 180 | Previous month |
| 183 | Next month |
| 181 | Previous year |
| 182 | Next year |
| ESC | Return to today |

## Requirements

- M5Stack device
- M5Stack MicroPython firmware
- MatrixKeyboard module

## Usage

Upload `li/cale/calendar.py` to your M5Stack device and run it.

## Tags

- V0.1 - Initial release
