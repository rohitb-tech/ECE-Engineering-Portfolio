bool lit = false;
void setup() {
    Serial.begin(9600);
    pinMode(6, OUTPUT);
}
void loop() {
    int sample = analogRead(A0);
    if (sample < 350) lit = true;
    if (sample > 550) lit = false;
    digitalWrite(6, lit ? HIGH : LOW);
    Serial.println(sample);
    delay(100);
}
