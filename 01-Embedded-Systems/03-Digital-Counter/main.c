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

void main(void) {
    unsigned char count = 0;
    while (1) {
        P1 = (unsigned char)~count; // lit LEDs represent ones
        wait_ms(1000);
        count = (count + 1) & 15;
    }
}
