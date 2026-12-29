#include <IWatchdog.h>
bool state = false;
void setup() {
    Serial.begin(115200);
    pinMode(LED_BUILTIN, OUTPUT);
    if (IWatchdog.isReset(true)) Serial.println("Watchdog reset");
    else Serial.println("Boot");
    IWatchdog.begin(2000000UL); // microseconds
}
void loop() {
    if (Serial.available() && Serial.read() == 'x') {
        Serial.println("Refresh stopped");
        while (true) { delay(10); }
    }
    state = !state;
    digitalWrite(LED_BUILTIN, state);
    IWatchdog.reload();
    delay(250);
}
