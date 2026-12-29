void setup() {
    Serial.begin(115200);
    Serial.println("UART ready");
}
void loop() {
    if (Serial.available() > 0) {
        int incoming = Serial.read();
        if (incoming >= 0) Serial.write((uint8_t) incoming);
    }
}
