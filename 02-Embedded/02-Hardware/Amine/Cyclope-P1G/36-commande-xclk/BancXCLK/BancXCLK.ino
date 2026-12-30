// Banc isolé ESP32-S3 avec charge fictive. Ne pas installer sur le produit.
#include <Arduino.h>
#include <driver/gpio.h>
#if !defined(CONFIG_IDF_TARGET_ESP32S3)
#error "Banc reserve a ESP32-S3"
#endif
constexpr uint8_t signalPin = 11;
constexpr gpio_num_t gpio = GPIO_NUM_11;
constexpr uint32_t clockHz = 20000000;
constexpr uint32_t durationMs = 5000;
constexpr gpio_drive_cap_t levels[] = {
  GPIO_DRIVE_CAP_0, GPIO_DRIVE_CAP_1, GPIO_DRIVE_CAP_2, GPIO_DRIVE_CAP_3
};
static bool attached = false;
static uint32_t started;
static void stopClock() {
  if (attached) {
    const bool off = ledcWrite(signalPin, 0);
    const bool detached = ledcDetach(signalPin);
    if (!off || !detached) Serial.println("ERREUR arret, verifier GPIO11");
    attached = false;
  }
  pinMode(signalPin, INPUT);
}
static void runClock(unsigned level) {
  stopClock();
  if (level >= 4 || !(attached = ledcAttach(signalPin, clockHz, 1))) {
    Serial.println("ERREUR configuration LEDC");
    return;
  }
  gpio_drive_cap_t observed = GPIO_DRIVE_CAP_MAX;
  if (gpio_set_drive_capability(gpio, levels[level]) != ESP_OK ||
      gpio_get_drive_capability(gpio, &observed) != ESP_OK ||
      observed != levels[level] || !ledcWrite(signalPin, 1) ||
      ledcReadFreq(signalPin) != clockHz || ledcRead(signalPin) != 1) {
    stopClock();
    Serial.println("ERREUR commande ou relecture");
    return;
  }
  started = millis();
  Serial.printf("GPIO11 niveau=%u relu=%d consigne_Hz=%lu duree_ms=%lu\n",
                level, int(observed), (unsigned long)clockHz, (unsigned long)durationMs);
}
void setup() {
  stopClock();
  Serial.begin(115200);
  Serial.println("Banc isole. Envoyer X0, X1, X2 ou X3 avec fin de ligne. S arrete.");
}
void loop() {
  if (attached && uint32_t(millis() - started) >= durationMs) {
    stopClock();
    Serial.println("Fin de fenetre");
  }
  static char cmd[2];
  static unsigned length = 0;
  if (Serial.available()) {
    const char c = char(Serial.read());
    if (c == 'S') { stopClock(); length = 3; }
    else if (c == '\n' || c == '\r') {
      if (!attached && length == 2 && cmd[0] == 'X' && cmd[1] >= '0' && cmd[1] <= '3')
        runClock(cmd[1] - '0');
      length = 0;
    } else if (length < sizeof cmd) cmd[length++] = c;
    else length = 3;
  }
  delay(1);
}
