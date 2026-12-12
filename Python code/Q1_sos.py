# Q01【單一模組｜LED】求救燈 SOS# 生活情境：登山迷路時，用手電筒打摩斯密碼 SOS：短短短、長長長、短短短。
# 要求：
#   1. 短閃亮 0.2 秒、長閃亮 0.6 秒，每次閃完暗 0.2 秒
#   2. 三個字母之間多停 0.6 秒
#   3. 整組 SOS 重複 2 次
# 提示：寫一個 flash(sec) 函式，再用串列 [0.2,0.2,0.2,0.6,0.6,0.6,0.2,0.2,0.2] 走一遍。
# 接線：GP15 → 220Ω → LED 長腳，短腳 → GND

from machine import Pin
import time

# 設定 LED 接腳
led = Pin(15, Pin.OUT)

# TODO 1：亮 sec 秒，再暗 0.2 秒
def flash(sec):
    led.value(1)
    time.sleep(sec)
    led.value(0)
    time.sleep(0.2)

# SOS 摩斯密碼
sos = [0.2, 0.2, 0.2,
       0.6, 0.6, 0.6,
       0.2, 0.2, 0.2]

# TODO 2：整組 SOS 重複 2 次
for i in range(2):
    for sec in sos:
        flash(sec)

    # 三個字母之間多停 0.6 秒
    if i < 1:
        time.sleep(0.6)