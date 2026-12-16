#include <M5Unified.h>
#include <WiFi.h>
#include "secrets.h"   // Wi-Fi credentials (not committed to GitHub)

// Button state that will be sent to the mobile app in the next step
String lastButton = "-";       // "A" or "B"
String lastEvent  = "-";       // "PRESSED", "CLICK" or "DOUBLE_CLICK"
unsigned long eventId = 0;     // Increases on every event, so the app can detect new ones

// Connect to the hotspot (wait up to 30 seconds)
void connectWifi() {
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASS);
  Serial.printf("Connecting to %s", WIFI_SSID);
  unsigned long start = millis();
  while (WiFi.status() != WL_CONNECTED && millis() - start < 30000) {
    delay(500);
    Serial.print(".");
  }
  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\nConnected! IP: " + WiFi.localIP().toString());
  } else {
    Serial.printf("\nFailed, status = %d\n", WiFi.status());
  }
}

// Redraw the screen: Wi-Fi status on top, last button event below
void showStatus() {
  M5.Display.fillScreen(TFT_BLACK);
  M5.Display.setCursor(0, 0);
  if (WiFi.status() == WL_CONNECTED) {
    M5.Display.println("Wi-Fi OK");
    M5.Display.println(WiFi.localIP().toString());
  } else {
    M5.Display.println("Wi-Fi FAILED");
    M5.Display.println();
  }
  M5.Display.println();
  M5.Display.printf("#%lu Button %s\n", eventId, lastButton.c_str());
  M5.Display.println(lastEvent);
}

// Store a new button event and show it
void onButtonEvent(const char* button, const char* event) {
  lastButton = button;
  lastEvent = event;
  eventId++;
  Serial.printf("#%lu Button %s: %s\n", eventId, button, event);
  showStatus();
}

// Check the three events of one button
void checkButton(m5::Button_Class& btn, const char* name) {
  if (btn.wasPressed())       onButtonEvent(name, "PRESSED");
  if (btn.wasSingleClicked()) onButtonEvent(name, "CLICK");
  if (btn.wasDoubleClicked()) onButtonEvent(name, "DOUBLE_CLICK");
}

void setup() {
  auto cfg = M5.config();
  M5.begin(cfg);
  Serial.begin(115200);
  M5.Display.setRotation(1);   // Landscape
  M5.Display.setTextSize(2);
  M5.Display.println("Connecting...");
  connectWifi();
  showStatus();
}

void loop() {
  M5.update();                 // Read the latest button states
  checkButton(M5.BtnA, "A");
  checkButton(M5.BtnB, "B");
  delay(5);
}