import time
import threading
import tkinter as tk
import Adafruit_ADS1x15

# ────────────────────────────────────────────────
# ADC 설정
ADC = Adafruit_ADS1x15.ADS1115(address=0x48, busnum=1)
ADC_CHANNEL = 3
GAIN = 1

# 보정값
MIN_ADC_VALUE = 7000
MAX_ADC_VALUE = 130000
MAX_HEIGHT_CM = 50.0

# ────────────────────────────────────────────────
# 초기 데이터
current_temp = 25.0
current_level = 0.0
set_temp = 24.0

# ────────────────────────────────────────────────
# GUI 업데이트 함수
def update_gui():
    temperature_label.config(text=f"현재 수온: {current_temp:.1f} °C")
    water_level_label.config(text=f"현재 수위: {current_level:.2f} cm")

# ────────────────────────────────────────────────
# 설정 온도 변경 함수
def update_temp():
    global set_temp
    try:
        new_temp = float(temp_entry.get())
        if 20 <= new_temp <= 30:
            set_temp = new_temp
            set_temp_label.config(text=f"{set_temp}°C")
        else:
            set_temp_label.config(text="❌ 20~30 사이의 값 입력!")
    except ValueError:
        set_temp_label.config(text="❌ 숫자만 입력!")

# ────────────────────────────────────────────────
# 수위 측정 쓰레드
def read_water_level():
    global current_level
    while True:
        adc_value = ADC.read_adc(ADC_CHANNEL, gain=GAIN)
        adc_value = max(MIN_ADC_VALUE, min(MAX_ADC_VALUE, adc_value))
        current_level = (adc_value - MIN_ADC_VALUE) / (MAX_ADC_VALUE - MIN_ADC_VALUE) * MAX_HEIGHT_CM
        update_gui()
        time.sleep(1)

# ────────────────────────────────────────────────
# Tkinter GUI 설정
root = tk.Tk()
root.title("수족관 모니터링 시스템")

temperature_label = tk.Label(root, text="현재 수온: -- °C", font=("Arial", 14))
temperature_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

tk.Label(root, text="설정된 온도:", font=("Arial", 14)).grid(row=0, column=2, padx=10, pady=10, sticky="w")
set_temp_label = tk.Label(root, text=f"{set_temp}°C")
set_temp_label.grid(row=0, column=3)

water_level_label = tk.Label(root, text="현재 수위: -- cm", font=("Arial", 14))
water_level_label.grid(row=2, column=0, padx=10, pady=10, sticky="w")

fan_status_label = tk.Label(root, text="냉각팬 상태: 알 수 없음", font=("Arial", 14))
fan_status_label.grid(row=3, column=0, padx=10, pady=10, sticky="w")

next_feed_label = tk.Label(root, text="다음 급식 예정: --", font=("Arial", 14))
next_feed_label.grid(row=4, column=0, padx=10, pady=10, sticky="w")

tk.Label(root, text="새로운 온도 입력 (20~30):", font=("Arial", 12)).grid(row=5, column=0)
temp_entry = tk.Entry(root)
temp_entry.grid(row=5, column=1)

update_button = tk.Button(root, text="변경", command=update_temp)
update_button.grid(row=6, columnspan=4)

# ────────────────────────────────────────────────
# 수위 측정 쓰레드 시작
threading.Thread(target=read_water_level, daemon=True).start()

# GUI 실행
root.mainloop()