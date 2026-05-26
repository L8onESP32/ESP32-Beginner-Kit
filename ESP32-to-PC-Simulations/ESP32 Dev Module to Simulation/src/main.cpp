#include <Arduino.h>

void setup() {
  Serial.begin(115200);
  Serial.println("ESP32 ready");
}

void loop() {
  static unsigned long last = 0;
  if (millis() - last >= 2000) {
    last = millis();
    Serial.println("Hello from ESP32");
  }
  // Ignore any incoming data (do NOT echo)
  while (Serial.available()) {
    Serial.read();  // just discard
  }
}