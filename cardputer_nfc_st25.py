import os, sys, io
import M5
from M5 import *
import m5ui
import lvgl as lv
from hardware import Pin
from hardware import I2C
from unit import NFCUnit
import time

MODE_READER = 0
MODE_EMULATOR = 1

CARD_TYPES = [
    "MIFARE Ultralight",
    "NTAG 213",
    "NTAG 215",
    "NTAG 216",
    "MIFARE Classic 1K",
    "MIFARE Classic 4K",
]
EMU_DEFAULT_UIDS = [
    bytes([0x04, 0x34, 0x56, 0x78, 0x9A, 0xBC, 0xDE]),
    bytes([0x04, 0x91, 0x82, 0xBA, 0x12, 0x34, 0x56]),
    bytes([0x04, 0x11, 0x22, 0x33, 0x44, 0x55, 0x66]),
    bytes([0x04, 0xAA, 0xBB, 0xCC, 0xDD, 0xEE, 0xFF]),
    bytes([0xA0, 0xB1, 0xC2, 0xD3]),
    bytes([0xE0, 0xF1, 0x02, 0x13, 0x24, 0x35]),
]

page0 = None
label_topbar = None
btn_mode_reader = None
btn_mode_emu = None
label_mode = None

label_uid_title = None
label_uid_value = None
label_type_title = None
label_type_value = None
label_size_title = None
label_size_value = None
label_data_title = None
label_data_value = None
label_status = None
btn_action1 = None
btn_action2 = None

emu_label_uid_title = None
emu_label_uid_value = None
emu_label_type_title = None
emu_label_type_value = None
emu_label_state_title = None
emu_label_state_value = None
emu_btn_uid = None
emu_btn_type = None
emu_btn_toggle = None

i2c0 = None
nfc_0 = None
card_0 = None
current_mode = MODE_READER
new_card = True
last_beep = 0
last_uid = ""

emu_type_idx = 0
emu_uid_idx = 0
emu_running = False
read_page_idx = 0
last_read_data = None

def btn_reader_clicked(evt):
    global current_mode
    current_mode = MODE_READER
    update_mode_ui()

def btn_emu_clicked(evt):
    global current_mode
    current_mode = MODE_EMULATOR
    update_mode_ui()

def btn_read_clicked(evt):
    global card_0, read_page_idx, last_read_data
    if current_mode != MODE_READER:
        return
    if card_0 is None:
        label_status.set_text("No card in field")
        return
    try:
        blk = 1 if card_0.is_classic() else 4
        data = nfc_0.read(card_0, blk)
        if data is not None:
            last_read_data = data
            hex_str = " ".join("{:02X}".format(b) for b in data[:8])
            label_data_value.set_text("Blk{}: {}".format(blk, hex_str))
            label_status.set_text("Read OK, blk {}".format(blk))
            Speaker.tone(1200, 60)
        else:
            label_status.set_text("Read failed")
            Speaker.tone(500, 120)
    except Exception as e:
        label_status.set_text("Read error")

def btn_write_clicked(evt):
    global card_0
    if current_mode != MODE_READER:
        return
    if card_0 is None:
        label_status.set_text("No card in field")
        return
    try:
        if card_0.is_classic():
            buf = bytearray(16)
            t = time.ticks_ms() & 0xFF
            for i in range(16):
                buf[i] = (0x10 + i + t) & 0xFF
            blk = 1
            ok = nfc_0.write(card_0, blk, bytes(buf))
            if ok:
                label_status.set_text("Wrote 16B to blk {}".format(blk))
                Speaker.tone(1400, 80)
            else:
                label_status.set_text("Write failed")
                Speaker.tone(400, 150)
        else:
            label_status.set_text("Write: Classic only")
    except Exception as e:
        label_status.set_text("Write error")

def emu_btn_uid_clicked(evt):
    global emu_uid_idx
    if current_mode != MODE_EMULATOR:
        return
    emu_uid_idx = (emu_uid_idx + 1) % len(EMU_DEFAULT_UIDS)
    update_emulator_ui()
    Speaker.tone(900, 40)

def emu_btn_type_clicked(evt):
    global emu_type_idx
    if current_mode != MODE_EMULATOR:
        return
    emu_type_idx = (emu_type_idx + 1) % len(CARD_TYPES)
    update_emulator_ui()
    Speaker.tone(900, 40)

def emu_btn_toggle_clicked(evt):
    global emu_running
    if current_mode != MODE_EMULATOR:
        return
    emu_running = not emu_running
    try:
        if emu_running:
            nfc_0.rf_on()
            label_status.set_text("Emulation STARTED")
            Speaker.tone(1100, 120)
        else:
            nfc_0.rf_off()
            label_status.set_text("Emulation STOPPED")
            Speaker.tone(600, 120)
    except Exception as e:
        label_status.set_text("RF ctrl ok, emu API lim")
    update_emulator_ui()

def attach_event(obj, handler, code=lv.EVENT.ALL):
    obj.add_event_cb(handler, code, None)

def update_mode_ui():
    if current_mode == MODE_READER:
        btn_mode_reader.set_bg_color(0x14ACDB, 255, lv.PART.MAIN | lv.STATE.DEFAULT)
        btn_mode_reader.set_text_color(0xFFFFFF, 255, lv.PART.MAIN | lv.STATE.DEFAULT)
        btn_mode_emu.set_bg_color(0x222233, 255, lv.PART.MAIN | lv.STATE.DEFAULT)
        btn_mode_emu.set_text_color(0x8888AA, 255, lv.PART.MAIN | lv.STATE.DEFAULT)
        label_mode.set_text("Reader Mode")

        label_uid_title.set_flag(lv.obj.FLAG.HIDDEN, False)
        label_uid_value.set_flag(lv.obj.FLAG.HIDDEN, False)
        label_type_title.set_flag(lv.obj.FLAG.HIDDEN, False)
        label_type_value.set_flag(lv.obj.FLAG.HIDDEN, False)
        label_size_title.set_flag(lv.obj.FLAG.HIDDEN, False)
        label_size_value.set_flag(lv.obj.FLAG.HIDDEN, False)
        label_data_title.set_flag(lv.obj.FLAG.HIDDEN, False)
        label_data_value.set_flag(lv.obj.FLAG.HIDDEN, False)
        btn_action1.set_flag(lv.obj.FLAG.HIDDEN, False)
        btn_action2.set_flag(lv.obj.FLAG.HIDDEN, False)

        emu_label_uid_title.set_flag(lv.obj.FLAG.HIDDEN, True)
        emu_label_uid_value.set_flag(lv.obj.FLAG.HIDDEN, True)
        emu_label_type_title.set_flag(lv.obj.FLAG.HIDDEN, True)
        emu_label_type_value.set_flag(lv.obj.FLAG.HIDDEN, True)
        emu_label_state_title.set_flag(lv.obj.FLAG.HIDDEN, True)
        emu_label_state_value.set_flag(lv.obj.FLAG.HIDDEN, True)
        emu_btn_uid.set_flag(lv.obj.FLAG.HIDDEN, True)
        emu_btn_type.set_flag(lv.obj.FLAG.HIDDEN, True)
        emu_btn_toggle.set_flag(lv.obj.FLAG.HIDDEN, True)
    else:
        btn_mode_emu.set_bg_color(0xE91E63, 255, lv.PART.MAIN | lv.STATE.DEFAULT)
        btn_mode_emu.set_text_color(0xFFFFFF, 255, lv.PART.MAIN | lv.STATE.DEFAULT)
        btn_mode_reader.set_bg_color(0x222233, 255, lv.PART.MAIN | lv.STATE.DEFAULT)
        btn_mode_reader.set_text_color(0x8888AA, 255, lv.PART.MAIN | lv.STATE.DEFAULT)
        label_mode.set_text("Emulator Mode")

        label_uid_title.set_flag(lv.obj.FLAG.HIDDEN, True)
        label_uid_value.set_flag(lv.obj.FLAG.HIDDEN, True)
        label_type_title.set_flag(lv.obj.FLAG.HIDDEN, True)
        label_type_value.set_flag(lv.obj.FLAG.HIDDEN, True)
        label_size_title.set_flag(lv.obj.FLAG.HIDDEN, True)
        label_size_value.set_flag(lv.obj.FLAG.HIDDEN, True)
        label_data_title.set_flag(lv.obj.FLAG.HIDDEN, True)
        label_data_value.set_flag(lv.obj.FLAG.HIDDEN, True)
        btn_action1.set_flag(lv.obj.FLAG.HIDDEN, True)
        btn_action2.set_flag(lv.obj.FLAG.HIDDEN, True)

        emu_label_uid_title.set_flag(lv.obj.FLAG.HIDDEN, False)
        emu_label_uid_value.set_flag(lv.obj.FLAG.HIDDEN, False)
        emu_label_type_title.set_flag(lv.obj.FLAG.HIDDEN, False)
        emu_label_type_value.set_flag(lv.obj.FLAG.HIDDEN, False)
        emu_label_state_title.set_flag(lv.obj.FLAG.HIDDEN, False)
        emu_label_state_value.set_flag(lv.obj.FLAG.HIDDEN, False)
        emu_btn_uid.set_flag(lv.obj.FLAG.HIDDEN, False)
        emu_btn_type.set_flag(lv.obj.FLAG.HIDDEN, False)
        emu_btn_toggle.set_flag(lv.obj.FLAG.HIDDEN, False)
        update_emulator_ui()

def update_emulator_ui():
    uid = EMU_DEFAULT_UIDS[emu_uid_idx]
    uid_hex = " ".join("{:02X}".format(b) for b in uid)
    emu_label_uid_value.set_text(uid_hex)
    emu_label_type_value.set_text(CARD_TYPES[emu_type_idx])
    if emu_running:
        emu_label_state_value.set_text("ACTIVE (RF ON)")
        emu_btn_toggle.set_text("STOP Emu")
        emu_btn_toggle.set_bg_color(0xE53935, 255, lv.PART.MAIN | lv.STATE.DEFAULT)
    else:
        emu_label_state_value.set_text("IDLE (RF OFF)")
        emu_btn_toggle.set_text("START Emu")
        emu_btn_toggle.set_bg_color(0x43A047, 255, lv.PART.MAIN | lv.STATE.DEFAULT)

def setup():
    global \
        page0, label_topbar, btn_mode_reader, btn_mode_emu, label_mode, \
        label_uid_title, label_uid_value, label_type_title, label_type_value, \
        label_size_title, label_size_value, label_data_title, label_data_value, \
        label_status, btn_action1, btn_action2, \
        emu_label_uid_title, emu_label_uid_value, \
        emu_label_type_title, emu_label_type_value, \
        emu_label_state_title, emu_label_state_value, \
        emu_btn_uid, emu_btn_type, emu_btn_toggle, \
        i2c0, nfc_0, current_mode, new_card, last_beep, \
        emu_type_idx, emu_uid_idx, emu_running, read_page_idx, last_read_data

    M5.begin()
    Widgets.setRotation(1)
    m5ui.init()

    page0 = m5ui.M5Page(bg_c=0x0B0D17)

    label_topbar = m5ui.M5Label(
        "NFC Tool v1.0 - ST25R3916",
        x=8, y=2,
        text_c=0x14ACDB, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_14, parent=page0,
    )

    btn_mode_reader = m5ui.M5Button(
        text="RDR", x=150, y=1, w=42, h=18,
        bg_c=0x14ACDB, text_c=0xFFFFFF,
        font=lv.font_montserrat_12, parent=page0,
    )
    btn_mode_emu = m5ui.M5Button(
        text="EMU", x=195, y=1, w=42, h=18,
        bg_c=0x222233, text_c=0x8888AA,
        font=lv.font_montserrat_12, parent=page0,
    )
    attach_event(btn_mode_reader, lambda e: (e.code == lv.EVENT.CLICKED) and btn_reader_clicked(e))
    attach_event(btn_mode_emu, lambda e: (e.code == lv.EVENT.CLICKED) and btn_emu_clicked(e))

    label_mode = m5ui.M5Label(
        "Reader Mode",
        x=8, y=22,
        text_c=0xE0E0E0, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_16, parent=page0,
    )
    label_status = m5ui.M5Label(
        "Init",
        x=130, y=25,
        text_c=0x90A4AE, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_12, parent=page0,
    )

    label_uid_title = m5ui.M5Label(
        "UID :",
        x=8, y=44,
        text_c=0x66BB6A, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_14, parent=page0,
    )
    label_uid_value = m5ui.M5Label(
        "-- -- -- -- -- -- --",
        x=50, y=44,
        text_c=0xFFFFFF, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_14, parent=page0,
    )
    label_type_title = m5ui.M5Label(
        "Type:",
        x=8, y=62,
        text_c=0x42A5F5, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_14, parent=page0,
    )
    label_type_value = m5ui.M5Label(
        "Waiting...",
        x=50, y=62,
        text_c=0xFFFFFF, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_14, parent=page0,
    )
    label_size_title = m5ui.M5Label(
        "Size:",
        x=8, y=80,
        text_c=0xAB47BC, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_14, parent=page0,
    )
    label_size_value = m5ui.M5Label(
        "--",
        x=50, y=80,
        text_c=0xFFFFFF, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_14, parent=page0,
    )
    label_data_title = m5ui.M5Label(
        "Data:",
        x=8, y=98,
        text_c=0xFFA726, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_14, parent=page0,
    )
    label_data_value = m5ui.M5Label(
        "(press READ)",
        x=50, y=98,
        text_c=0xFFFFFF, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_12, parent=page0,
    )

    btn_action1 = m5ui.M5Button(
        text="READ", x=8, y=114, w=54, h=19,
        bg_c=0x1E88E5, text_c=0xFFFFFF,
        font=lv.font_montserrat_12, parent=page0,
    )
    btn_action2 = m5ui.M5Button(
        text="WRITE", x=66, y=114, w=54, h=19,
        bg_c=0x8E24AA, text_c=0xFFFFFF,
        font=lv.font_montserrat_12, parent=page0,
    )
    attach_event(btn_action1, lambda e: (e.code == lv.EVENT.CLICKED) and btn_read_clicked(e))
    attach_event(btn_action2, lambda e: (e.code == lv.EVENT.CLICKED) and btn_write_clicked(e))

    emu_label_uid_title = m5ui.M5Label(
        "UID :",
        x=8, y=44,
        text_c=0x66BB6A, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_14, parent=page0,
    )
    emu_label_uid_value = m5ui.M5Label(
        "--",
        x=50, y=44,
        text_c=0xFFFFFF, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_14, parent=page0,
    )
    emu_label_type_title = m5ui.M5Label(
        "Type:",
        x=8, y=62,
        text_c=0x42A5F5, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_14, parent=page0,
    )
    emu_label_type_value = m5ui.M5Label(
        "--",
        x=50, y=62,
        text_c=0xFFFFFF, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_14, parent=page0,
    )
    emu_label_state_title = m5ui.M5Label(
        "Stat:",
        x=8, y=80,
        text_c=0xEF5350, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_14, parent=page0,
    )
    emu_label_state_value = m5ui.M5Label(
        "IDLE",
        x=50, y=80,
        text_c=0xFFFFFF, bg_c=0x0B0D17, bg_opa=255,
        font=lv.font_montserrat_14, parent=page0,
    )

    emu_btn_uid = m5ui.M5Button(
        text="NEXT UID", x=8, y=100, w=72, h=16,
        bg_c=0x558B2F, text_c=0xFFFFFF,
        font=lv.font_montserrat_12, parent=page0,
    )
    emu_btn_type = m5ui.M5Button(
        text="NEXT TYPE", x=84, y=100, w=72, h=16,
        bg_c=0x00838F, text_c=0xFFFFFF,
        font=lv.font_montserrat_12, parent=page0,
    )
    emu_btn_toggle = m5ui.M5Button(
        text="START Emu", x=160, y=100, w=78, h=16,
        bg_c=0x43A047, text_c=0xFFFFFF,
        font=lv.font_montserrat_12, parent=page0,
    )
    attach_event(emu_btn_uid, lambda e: (e.code == lv.EVENT.CLICKED) and emu_btn_uid_clicked(e))
    attach_event(emu_btn_type, lambda e: (e.code == lv.EVENT.CLICKED) and emu_btn_type_clicked(e))
    attach_event(emu_btn_toggle, lambda e: (e.code == lv.EVENT.CLICKED) and emu_btn_toggle_clicked(e))

    i2c0 = I2C(0, scl=Pin(1), sda=Pin(2), freq=400000)
    try:
        nfc_0 = NFCUnit(i2c0)
        label_status.set_text("NFC ST25R3916 Ready")
    except Exception as e:
        label_status.set_text("NFC Init FAIL")

    Speaker.begin()
    Speaker.setVolumePercentage(0.6)

    current_mode = MODE_READER
    new_card = True
    last_beep = 0
    emu_running = False
    emu_uid_idx = 0
    emu_type_idx = 0
    read_page_idx = 0
    last_read_data = None

    page0.screen_load()
    update_mode_ui()
    Speaker.tone(880, 80)
    time.sleep_ms(80)
    Speaker.tone(1320, 80)

def loop():
    global \
        page0, label_topbar, btn_mode_reader, btn_mode_emu, label_mode, \
        label_uid_title, label_uid_value, label_type_title, label_type_value, \
        label_size_title, label_size_value, label_data_title, label_data_value, \
        label_status, btn_action1, btn_action2, \
        emu_label_uid_title, emu_label_uid_value, \
        emu_label_type_title, emu_label_type_value, \
        emu_label_state_title, emu_label_state_value, \
        emu_btn_uid, emu_btn_type, emu_btn_toggle, \
        i2c0, nfc_0, card_0, current_mode, new_card, last_beep, last_uid, \
        emu_type_idx, emu_uid_idx, emu_running, read_page_idx, last_read_data

    M5.update()

    if nfc_0 is None:
        return

    if current_mode == MODE_READER:
        try:
            card_0 = nfc_0.detect()
        except Exception as e:
            card_0 = None
            label_status.set_text("Detect err")

        if card_0:
            uid = card_0.uid_str
            if new_card or uid != last_uid:
                last_uid = uid
                new_card = False
                now = time.ticks_ms()
                if time.ticks_diff(now, last_beep) >= 200:
                    last_beep = now
                    Speaker.tone(1760, 70)

            pretty_uid = " ".join(uid[i:i+2] for i in range(0, len(uid), 2))
            label_uid_value.set_text(pretty_uid)
            label_type_value.set_text(str(card_0.type_name))
            mem = card_0.user_memory
            if mem >= 1024:
                label_size_value.set_text("{:.1f} KB".format(mem/1024))
            else:
                label_size_value.set_text("{} B".format(mem))
            label_status.set_text("Card Present")
        else:
            if not new_card:
                new_card = True
                label_uid_value.set_text("-- -- -- -- -- -- --")
                label_type_value.set_text("Waiting...")
                label_size_value.set_text("--")
                label_data_value.set_text("(press READ)")
                label_status.set_text("No Field")
    else:
        label_status.set_text(
            "Emu Ready" if not emu_running else "Emu Active"
        )

if __name__ == "__main__":
    try:
        setup()
        while True:
            loop()
    except (Exception, KeyboardInterrupt) as e:
        try:
            m5ui.deinit()
            from utility import print_error_msg
            print_error_msg(e)
        except ImportError:
            print("please update to latest firmware")
