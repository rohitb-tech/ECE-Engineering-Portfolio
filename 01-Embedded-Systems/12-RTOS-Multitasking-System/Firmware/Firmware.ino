#include <freertos/FreeRTOS.h>
#include <freertos/task.h>

struct Channel { int pin; unsigned int halfPeriod; };
Channel fastLed = {25, 250};
Channel slowLed = {26, 750};

void blinkTask(void *arg) {
    Channel *c = static_cast<Channel *>(arg);
    pinMode(c->pin, OUTPUT);
    TickType_t wake = xTaskGetTickCount();
    bool on = false;
    for (;;) {
        on = !on;
        digitalWrite(c->pin, on ? HIGH : LOW);
        vTaskDelayUntil(&wake, pdMS_TO_TICKS(c->halfPeriod));
    }
}
void setup() {
    Serial.begin(115200);
    if (xTaskCreate(blinkTask,"fast",2048,&fastLed,1,nullptr) != pdPASS)
        Serial.println("Fast task failed");
    if (xTaskCreate(blinkTask,"slow",2048,&slowLed,1,nullptr) != pdPASS)
        Serial.println("Slow task failed");
}
void loop() { delay(1000); }
