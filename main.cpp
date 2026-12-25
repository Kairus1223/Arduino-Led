#include <Arduino.h>
void setup() {
  pinMode(LED_BUILTIN, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  if (Serial.available()) {
    char c = Serial.read();
    if (c == '1') digitalWrite(LED_BUILTIN, HIGH);
    if (c == '0') digitalWrite(LED_BUILTIN, LOW);
    if (c == '1' || c == '0' || c == 's')
      Serial.println(digitalRead(LED_BUILTIN) ? '1' : '0');
  }
}
