#include <assert.h>
#include <math.h>
#include <stdio.h>

// An ideal 12-bit unipolar ADC. The input stays within the reference range.
static int adc(double volts) {
    assert(volts >= 0.0 && volts < 3.3);
    return (int)floor(volts * 4096.0 / 3.3);
}

static int sample(int n, int rate, double hz, double phase) {
    // For these four cases the frequencies are integer tenths of a hertz.
    // Fold to [0, 1/2] before evaluating the even cosine function.
    const int period = rate * 10;
    const int ticks = ((int)lround(hz * 10.0) * n + (int)lround(phase * period)) % period;
    const int folded = ticks <= period / 2 ? ticks : period - ticks;
    if (4 * folded == period) return adc(1.65); // exact zero at a quarter turn
    const double cycles = folded / (double)period;
    return adc(1.65 + 0.10 * cos(2.0 * acos(-1.0) * cycles));
}

static void capture(int rate, double hz, double phase) {
    const int count = 10 * rate;
    int lo = 4095, hi = 0, total = 0;
    for (int n = 0; n < count; ++n) {
        const int value = sample(n, rate, hz, phase);
        if (value < lo) lo = value;
        if (value > hi) hi = value;
        total += value;
        if (rate == 10 && hz == 49.9)
            assert(value == sample(n, rate, 0.1, 0.0));
    }
    if (rate == 10 && hz == 50.0) {
        assert(lo == hi);
        assert(lo == adc(phase == 0.0 ? 1.75 : 1.55));
    } else {
        assert(hi - lo > 240);
    }
    printf("%3d samples/s | %4.1f Hz | phase %.1f turn | %4d..%4d | mean %.2f codes\n",
           rate, hz, phase, lo, hi, total / (double)count);
}

int main(void) {
    capture(10, 50.0, 0.0);
    capture(10, 50.0, 0.5);
    capture(10, 49.9, 0.0);
    capture(240, 50.0, 0.0);
    return 0;
}
