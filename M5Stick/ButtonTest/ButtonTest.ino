#include <M5Unified.h>


void report(const char* name, const char* event) {
  Serial.printf("Button %s: %s\n", name, event);
  M5.Display.fillScreen(TFT_BLACK);
  M5.Display.setCursor(0, 20);
  M5.Display.printf("Button %s\n%s", name, event);
}


void checkButton(m5::Button_Class& btn, const char* name) {
  if (btn.wasPressed())       report(name, "PRESSED");
  if (btn.wasSingleClicked()) report(name, "CLICK");
  if (btn.wasDoubleClicked()) report(name, "DOUBLE CLICK");
}

void setup() {
  auto cfg = M5.config();
  M5.begin(cfg);
  Serial.begin(115200);
  M5.Display.setRotation(1);
  M5.Display.setTextSize(2);
  M5.Display.println("Press A or B");
}

void loop() {
  M5.update();
  checkButton(M5.BtnA, "A");
  checkButton(M5.BtnB, "B");
  delay(5);
}