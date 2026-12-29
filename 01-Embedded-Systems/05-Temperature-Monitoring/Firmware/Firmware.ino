const float referenceV = 5.0f;
void setup() { Serial.begin(9600); }
void loop() {
    long sum = 0;
    for (int i = 0; i < 16; ++i) sum += analogRead(A0);
    float volts = sum * referenceV / (16.0f * 1024.0f);
    Serial.print((volts - 0.5f) * 100.0f, 1);
    Serial.println(" C");
    delay(500);
}
