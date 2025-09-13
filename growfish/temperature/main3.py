from gpiozero import OutputDevice
import serial
import time

RELAY_PIN = 21  # 릴레이 IN 핀 연결된 GPIO 번호
fan = OutputDevice(RELAY_PIN, active_high=True, initial_value=False)

# 아두이노 연결 포트 확인 (/dev/ttyUSB0 또는 /dev/ttyACM0)
ser = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)
time.sleep(2)  # 시리얼 초기화 대기

try:
    while True:
        if ser.in_waiting > 0:
            try:
                temp_str = ser.readline().decode('utf-8').strip()
                temp = float(temp_str)
                print(f"현재 온도: {temp}°C")

                if temp >= 25:
                    fan.on()
                    print("팬 ON")
                else:
                    fan.off()
                    print("팬 OFF")

            except ValueError:
                # 숫자 변환 실패 시 무시
                pass
        time.sleep(1)

except KeyboardInterrupt:
    fan.off()
    ser.close()