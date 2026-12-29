#include <REG51.H>

// Classic 12-clock core, 12 MHz. Mode 1 counts 1000 ticks per overflow.
void wait_ms(unsigned int ms) {
    TMOD = (TMOD & 0xF0) | 0x01;
    while (ms--) {
        TR0 = 0;
        TH0 = 0xFC;
        TL0 = 0x18;
        TF0 = 0;
        TR0 = 1;
        while (!TF0) {}
        TR0 = 0;
    }
}

sbit rs = P3^0;
sbit enableLCD = P3^1;

void sendLCD(unsigned char value, unsigned char isText) {
    rs = isText;
    P2 = value;
    wait_ms(1);
    enableLCD = 1;
    wait_ms(1);
    enableLCD = 0;
    wait_ms(3);
}

unsigned char code line[] = "ECE LAB";
void main(void) {
    unsigned char i;

    enableLCD = 0;
    wait_ms(50);
    sendLCD(0x30, 0);
    wait_ms(5);
    sendLCD(0x30, 0);
    sendLCD(0x30, 0);
    sendLCD(0x38, 0);
    sendLCD(0x08, 0);
    sendLCD(0x01, 0);
    sendLCD(0x06, 0);
    sendLCD(0x0C, 0);
    for (i = 0; line[i]; ++i) sendLCD(line[i], 1);
    while (1) {}
}
