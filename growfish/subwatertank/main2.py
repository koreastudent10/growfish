import time
import Adafruit_ADS1x15

# ADS1115 객체 생성
adc = Adafruit_ADS1x15.ADS1115(address=0x48, busnum=1)

# 설정값
ADC_CHANNEL = 3
GAIN = 1

MIN_ADC_VALUE = 6000
MAX_ADC_VALUE = 135000
MAX_HEIGHT_CM = 30.0

try:
    while True:
        adc_value = adc.read_adc(ADC_CHANNEL, gain=GAIN)
        print(f"ADC 값: {adc_value}")

        if adc_value < MIN_ADC_VALUE:
            water_level_cm = 0.0
        elif adc_value > MAX_ADC_VALUE:
            water_level_cm = MAX_HEIGHT_CM
        else:
            water_level_cm = 30 - ((adc_value - MIN_ADC_VALUE) / (MAX_ADC_VALUE - MIN_ADC_VALUE) * MAX_HEIGHT_CM)

        print(f"현재 수위: {water_level_cm:.2f} cm\n")
        time.sleep(1)

except KeyboardInterrupt:
    print("측정 종료.")