# li-cale

M5Stack Calendar Application for Cardputer.

Cardputer日历应用。

## Features / 功能

- Display monthly calendar on Cardputer LCD screen
- Navigate between months and years using MatrixKeyboard
- Highlight current day with red underline
- Weekend days shown in orange

在Cardputer LCD屏幕上显示月历，通过矩阵键盘切换年月，当日日期红色下划线标注，周末橙色显示。

## File Structure / 文件结构

```
li/cale/calendar.py   # Main calendar application / 主日历程序
```

## Controls / 按键说明

| Key / 按键 | Action / 功能 |
|------------|---------------|
| Fn + ← | Previous month / 上一月 |
| Fn + → | Next month / 下一月 |
| Fn + ↑ | Previous year / 上一年 |
| Fn + ↓ | Next year / 下一年 |
| Fn + ESC | Return to today / 回到今天 |

## Requirements / 环境要求

- Cardputer 1.1
- UIFlow2 firmware / UIFlow2 固件

## Usage / 使用方法

Upload `li/cale/calendar.py` to your Cardputer and run it.

将 `li/cale/calendar.py` 上传至 Cardputer 后运行。

## Tags / 版本标签

- V0.1 - Initial release / 初始版本
