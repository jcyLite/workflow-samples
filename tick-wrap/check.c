/* Host-only fixture for a wrapping millisecond tick. No board dependencies. */
#include <inttypes.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

static bool expired(uint32_t start, uint32_t now, uint32_t interval)
{
    const uint32_t elapsed = (uint32_t)(now - start);
    return elapsed >= interval;
}

int main(void)
{
    const uint32_t start = UINT32_MAX - 2;
    const uint32_t interval = 5;
    const uint32_t deadline = (uint32_t)(start + interval);
    const uint32_t ticks[] = {UINT32_MAX - 2, UINT32_MAX - 1, UINT32_MAX, 0, 1, 2, 3};

    puts("tick        naive elapsed-based");
    for (size_t i = 0; i < sizeof ticks / sizeof ticks[0]; ++i) {
        const bool naive = ticks[i] >= deadline;
        const bool actual = expired(start, ticks[i], interval);
        printf("%10" PRIu32 "  %d     %d\n", ticks[i], naive, actual);
        if (actual != (i >= interval)) return 1;
    }
    if (!expired(0, 0, 0) || !expired(1, 0, UINT32_MAX)) return 2;

    /* Compare to unwrapped time for every 8-bit triple within one cycle. */
    uint32_t checks = 0;
    for (unsigned s = 0; s < 256; ++s) {
        for (unsigned age = 0; age < 256; ++age) {
            const uint8_t t = (uint8_t)(s + age);
            const uint8_t elapsed = (uint8_t)(t - (uint8_t)s);
            for (unsigned wait = 0; wait < 256; ++wait) {
                if ((elapsed >= wait) != (age >= wait)) return 3;
                ++checks;
            }
        }
    }
    printf("%" PRIu32 " reduced-width cases passed.\n", checks);
    return 0;
}
