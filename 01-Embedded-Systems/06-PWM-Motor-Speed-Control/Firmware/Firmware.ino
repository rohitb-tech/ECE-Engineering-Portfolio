const int gate = 9;
void setup() {
    pinMode(gate, OUTPUT);
    analogWrite(gate, 0);
    Serial.begin(9600);
}
void loop() {
    int duty = analogRead(A0) / 4;
    analogWrite(gate, duty);
    Serial.println(duty);
    delay(100);
}
