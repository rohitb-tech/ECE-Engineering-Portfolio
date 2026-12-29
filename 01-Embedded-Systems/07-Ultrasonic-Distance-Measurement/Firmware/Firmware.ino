const int trig = 7, echoPin = 8;
void setup() {
    Serial.begin(9600);
    pinMode(trig, OUTPUT);
    pinMode(echoPin, INPUT);
}
void loop() {
    digitalWrite(trig, LOW);
    delayMicroseconds(3);
    digitalWrite(trig, HIGH);
    delayMicroseconds(10);
    digitalWrite(trig, LOW);
    unsigned long us = pulseIn(echoPin, HIGH, 30000UL);
    if (!us) Serial.println("No echo");
    else {
        Serial.print(us * 0.0343f / 2.0f, 1);
        Serial.println(" cm");
    }
    delay(150);
}
