import M5
from M5 importimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kbimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y,import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7,import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if mimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9,import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leapimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m +=import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

defimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    monthimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000,import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - lenimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We",import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month,import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) //import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 2import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) *import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year ==import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Limport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col *import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF333import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dyimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col ==import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x00import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x000000, 0xFFFFFF)

        M5.Lcd.drawString(dsimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x000000, 0xFFFFFF)

        M5.Lcd.drawString(ds, dx, dy)

def handle_key(key):
    global year, month
    changedimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x000000, 0xFFFFFF)

        M5.Lcd.drawString(ds, dx, dy)

def handle_key(key):
    global year, month
    changed = False
    if key == 180:
        month -= 1
import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x000000, 0xFFFFFF)

        M5.Lcd.drawString(ds, dx, dy)

def handle_key(key):
    global year, month
    changed = False
    if key == 180:
        month -= 1
        changed = True
    elif key == 183:
        month += 1
import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x000000, 0xFFFFFF)

        M5.Lcd.drawString(ds, dx, dy)

def handle_key(key):
    global year, month
    changed = False
    if key == 180:
        month -= 1
        changed = True
    elif key == 183:
        month += 1
        changed = True
    elif key == 181:
        year -= 1
        changed = True
    elif key ==import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x000000, 0xFFFFFF)

        M5.Lcd.drawString(ds, dx, dy)

def handle_key(key):
    global year, month
    changed = False
    if key == 180:
        month -= 1
        changed = True
    elif key == 183:
        month += 1
        changed = True
    elif key == 181:
        year -= 1
        changed = True
    elif key == 182:
        year += 1
        changed = True
    elif keyimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x000000, 0xFFFFFF)

        M5.Lcd.drawString(ds, dx, dy)

def handle_key(key):
    global year, month
    changed = False
    if key == 180:
        month -= 1
        changed = True
    elif key == 183:
        month += 1
        changed = True
    elif key == 181:
        year -= 1
        changed = True
    elif key == 182:
        year += 1
        changed = True
    elif key == 0x1B:
        year = today_year
        month = today_month
import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x000000, 0xFFFFFF)

        M5.Lcd.drawString(ds, dx, dy)

def handle_key(key):
    global year, month
    changed = False
    if key == 180:
        month -= 1
        changed = True
    elif key == 183:
        month += 1
        changed = True
    elif key == 181:
        year -= 1
        changed = True
    elif key == 182:
        year += 1
        changed = True
    elif key == 0x1B:
        year = today_year
        month = today_month
        changed = True

    if changed:
        if month < 1:
            monthimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x000000, 0xFFFFFF)

        M5.Lcd.drawString(ds, dx, dy)

def handle_key(key):
    global year, month
    changed = False
    if key == 180:
        month -= 1
        changed = True
    elif key == 183:
        month += 1
        changed = True
    elif key == 181:
        year -= 1
        changed = True
    elif key == 182:
        year += 1
        changed = True
    elif key == 0x1B:
        year = today_year
        month = today_month
        changed = True

    if changed:
        if month < 1:
            month = 12
            year -= 1
        elif month > 12:
import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x000000, 0xFFFFFF)

        M5.Lcd.drawString(ds, dx, dy)

def handle_key(key):
    global year, month
    changed = False
    if key == 180:
        month -= 1
        changed = True
    elif key == 183:
        month += 1
        changed = True
    elif key == 181:
        year -= 1
        changed = True
    elif key == 182:
        year += 1
        changed = True
    elif key == 0x1B:
        year = today_year
        month = today_month
        changed = True

    if changed:
        if month < 1:
            month = 12
            year -= 1
        elif month > 12:
            month = 1
            year += 1
        draw_calendar()

def setupimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x000000, 0xFFFFFF)

        M5.Lcd.drawString(ds, dx, dy)

def handle_key(key):
    global year, month
    changed = False
    if key == 180:
        month -= 1
        changed = True
    elif key == 183:
        month += 1
        changed = True
    elif key == 181:
        year -= 1
        changed = True
    elif key == 182:
        year += 1
        changed = True
    elif key == 0x1B:
        year = today_year
        month = today_month
        changed = True

    if changed:
        if month < 1:
            month = 12
            year -= 1
        elif month > 12:
            month = 1
            year += 1
        draw_calendar()

def setup():
    global kb, year, month,import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x000000, 0xFFFFFF)

        M5.Lcd.drawString(ds, dx, dy)

def handle_key(key):
    global year, month
    changed = False
    if key == 180:
        month -= 1
        changed = True
    elif key == 183:
        month += 1
        changed = True
    elif key == 181:
        year -= 1
        changed = True
    elif key == 182:
        year += 1
        changed = True
    elif key == 0x1B:
        year = today_year
        month = today_month
        changed = True

    if changed:
        if month < 1:
            month = 12
            year -= 1
        elif month > 12:
            month = 1
            year += 1
        draw_calendar()

def setup():
    global kb, year, month, today_year, today_month, today_day
    M5.begin()

    try:
import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x000000, 0xFFFFFF)

        M5.Lcd.drawString(ds, dx, dy)

def handle_key(key):
    global year, month
    changed = False
    if key == 180:
        month -= 1
        changed = True
    elif key == 183:
        month += 1
        changed = True
    elif key == 181:
        year -= 1
        changed = True
    elif key == 182:
        year += 1
        changed = True
    elif key == 0x1B:
        year = today_year
        month = today_month
        changed = True

    if changed:
        if month < 1:
            month = 12
            year -= 1
        elif month > 12:
            month = 1
            year += 1
        draw_calendar()

def setup():
    global kb, year, month, today_year, today_month, today_day
    M5.begin()

    try:
        t = time.localtime()
        today_year = t[0]
        today_month =import M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x000000, 0xFFFFFF)

        M5.Lcd.drawString(ds, dx, dy)

def handle_key(key):
    global year, month
    changed = False
    if key == 180:
        month -= 1
        changed = True
    elif key == 183:
        month += 1
        changed = True
    elif key == 181:
        year -= 1
        changed = True
    elif key == 182:
        year += 1
        changed = True
    elif key == 0x1B:
        year = today_year
        month = today_month
        changed = True

    if changed:
        if month < 1:
            month = 12
            year -= 1
        elif month > 12:
            month = 1
            year += 1
        draw_calendar()

def setup():
    global kb, year, month, today_year, today_month, today_day
    M5.begin()

    try:
        t = time.localtime()
        today_year = t[0]
        today_month = t[1]
        today_day = t[2]
    except:
        todayimport M5
from M5 import *
from hardware import MatrixKeyboard
import time

year = 0
month = 0
today_year = 0
today_month = 0
today_day = 0
kb = None

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def days_in_month(y, m):
    if m in (1, 3, 5, 7, 8, 10, 12):
        return 31
    if m in (4, 6, 9, 11):
        return 30
    return 29 if is_leap(y) else 28

def day_of_week(y, m, d):
    if m < 3:
        m += 12
        y -= 1
    c = y // 100
    ya = y % 100
    w = (ya + ya // 4 + c // 4 - 2 * c + 26 * (m + 1) // 10 + d - 1) % 7
    return w

def draw_calendar():
    M5.Lcd.fillScreen(0xFFFFFF)

    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    M5.Lcd.setTextSize(1)
    title = "{:04d} {}".format(year, month_names[month - 1])
    M5.Lcd.setTextColor(0x000000, 0xFFFFFF)
    M5.Lcd.drawString(title, (240 - len(title) * 6) // 2, 0)

    M5.Lcd.setTextSize(1)
    names = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    for i in range(7):
        if i == 0 or i == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x666666, 0xFFFFFF)
        M5.Lcd.drawString(names[i], i * 34 + 11, 14)

    dim = days_in_month(year, month)
    first_wd = day_of_week(year, month, 1)

    for d in range(1, dim + 1):
        col = (first_wd + d - 1) % 7
        row = (first_wd + d - 1) // 7
        ds = str(d)
        dy = row * 18 + 26
        dx = col * 34 + (34 - len(ds) * 6) // 2

        is_today = (d == today_day and year == today_year and month == today_month)

        if is_today:
            M5.Lcd.drawLine(col * 34 + 6, dy + 15, col * 34 + 28, dy + 15, 0xFF3333)
            M5.Lcd.drawLine(col * 34 + 6, dy + 16, col * 34 + 28, dy + 16, 0xFF3333)

        if col == 0 or col == 6:
            M5.Lcd.setTextColor(0xFF6600, 0xFFFFFF)
        else:
            M5.Lcd.setTextColor(0x000000, 0xFFFFFF)

        M5.Lcd.drawString(ds, dx, dy)

def handle_key(key):
    global year, month
    changed = False
    if key == 180:
        month -= 1
        changed = True
    elif key == 183:
        month += 1
        changed = True
    elif key == 181:
        year -= 1
        changed = True
    elif key == 182:
        year += 1
        changed = True
    elif key == 0x1B:
        year = today_year
        month = today_month
        changed = True

    if changed:
        if month < 1:
            month = 12
            year -= 1
        elif month > 12:
            month = 1
            year += 1
        draw_calendar()

def setup():
    global kb, year, month, today_year, today_month, today_day
    M5.begin()

    try:
        t = time.localtime()
        today_year = t[0]
        today_month = t[1]
        today_day = t[2]
    except:
        today_year = 2026
        today_month = 7
        today_day =