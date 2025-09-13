#include <Servo.h>

#define SECOND 1000UL
#define MINUTE (60UL * SECOND)
#define HOUR   (60UL * MINUTE)
#define DAY    (24UL * HOUR)     // 실제 실행 주기
//#define DAY  (5UL * SECOND)    // 테스트용 짧은 주기

const int SERVO_PIN       = 3;
const int FILL_DEGREE     = 5;
const int DISPENSE_DEGREE = 45;

Servo servo1;

// 시간 관리
unsigned long lastFeedTime = 0;

void setup() {
  Serial.begin(9600);
  servo1.attach(SERVO_PIN);
  servo1.write(FILL_DEGREE);
  delay(500);

  lastFeedTime = millis();
  Serial.println("자동 급식기 시작");
  Serial.println("시리얼에 'F' 또는 'f' 입력 시 즉시 급식");
}

void loop() {
  unsigned long now = millis();

  // 하루 주기 자동 급식
  if (now - lastFeedTime >= DAY) {
    feedFish();
    lastFeedTime = now;
  }

  // 시리얼 명령 수동 급식
  if (Serial.available() > 0) {
    char cmd = Serial.read();
    if (cmd == 'F' || cmd == 'f') {
      feedFish();
      lastFeedTime = now; // 수동 급식 시에도 기준 시간 갱신
    }
  }

  // 다른 작업 가능 (LED, 센서 등)
}

void feedFish() {
  Serial.println("급식 시작");
  servo1.write(FILL_DEGREE);
  delay(1000);
  servo1.write(DISPENSE_DEGREE);
  delay(1000);
  servo1.write(FILL_DEGREE);
  delay(1000);
  Serial.println("급식 완료");
}