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

sbit button = P3^2;
sbit lamp = P1^0;
volatile bit pending;

void falling_edge(void) interrupt 0 {
    EX0 = 0;
    pending = 1;
}

void main(void) {
    lamp = 1;
    button = 1;
    pending = 0;
    IT0 = 1;
    IE0 = 0;
    EX0 = 1;
    EA = 1;
    while (1) {
        if (pending) {
            pending = 0;
            wait_ms(20);
            if (!button) lamp = !lamp;
            do {
                while (!button) {}
                wait_ms(20);
            } while (!button);
            IE0 = 0;
            EX0 = 1;
        }
    }
}
