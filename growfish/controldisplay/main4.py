import tkinter as tk

# 초기 데이터
current_temp = 25.0  # 현재 수온
current_level = 10.2  # 현재 수위
set_temp = 24  # 설정된 온도

# 설정된 온도를 업데이트하는 함수
def update_temp():
    global set_temp
    try:
        new_temp = float(temp_entry.get())  # 입력값을 실수(float)로 변환j
        
        # 범위 검사 (20~30 사이인지 확인)
        if 20 <= new_temp <= 30:
            set_temp = new_temp
            set_temp_label.config(text=f"{set_temp}°C")  # 라벨 업데이트
        else:
            set_temp_label.config(text="❌ 20~30 사이의 값 입력!")  # 1에서 24의 숫자가 아닌 경우 오류 메시지 표시
    except ValueError:
        set_temp_label.config(text="❌ 숫자만 입력!")  # 숫자가 아닌 경우 오류 메시지 표시

# Tkinter 창 설정
root = tk.Tk()
root.title("수족관 모니터링 시스템")

# 현재 수온 표시 라벨
temperature_label = tk.Label(root, text="현재 수온: -- °C", font=("Arial", 14))
temperature_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

# 설정된 온도 표시
tk.Label(root, text="설정된 온도:", font=("Arial", 14)).grid(row=0, column=2, padx=10, pady=10, sticky="w")
set_temp_label = tk.Label(root, text=f"{set_temp}°C")
set_temp_label.grid(row=0, column=3)

# 현재 수위 표시 라벨 (백분율 및 ADC 값 출력)
water_level_label = tk.Label(root, text="현재 수위: -- cm", font=("Arial", 14))
water_level_label.grid(row=2, column=0, padx=10, pady=10, sticky="w")

# 냉각팬 상태 표시 라벨
fan_status_label = tk.Label(root, text="냉각팬 상태: 알 수 없음", font=("Arial", 14))
fan_status_label.grid(row=3, column=0, padx=10, pady=10, sticky="w")

# 다음 급식 예정 시간 라벨
next_feed_label = tk.Label(root, text="다음 급식 예정: --", font=("Arial", 14))
next_feed_label.grid(row=4, column=0, padx=10, pady=10, sticky="w")

# 사용자 입력 필드
tk.Label(root, text="새로운 온도 입력 (20~30):", font=("Arial", 12)).grid(row=5, column=0)
temp_entry = tk.Entry(root)
temp_entry.grid(row=5, column=1)

# 변경 버튼 추가
update_button = tk.Button(root, text="변경", command=update_temp)
update_button.grid(row=6, columnspan=4)

# GUI 실행
root.mainloop()