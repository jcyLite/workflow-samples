# When a ripple looks like a constant

This C11 simulation uses a 12-bit ideal ADC with a 3.3 V reference. Its input is a 1.65 V offset plus a 100 mV peak cosine. Each row covers ten seconds. Phase is in turns.

```sh
cc -std=c11 -O2 -Wall -Wextra -pedantic check.c -lm -o check
./check
```

```text
 10 samples/s | 50.0 Hz | phase 0.0 turn | 2172..2172 | mean 2172.00 codes
 10 samples/s | 50.0 Hz | phase 0.5 turn | 1923..1923 | mean 1923.00 codes
 10 samples/s | 49.9 Hz | phase 0.0 turn | 1923..2172 | mean 2047.51 codes
240 samples/s | 50.0 Hz | phase 0.0 turn | 1923..2172 | mean 2047.54 codes
```

At 10 samples per second, a 50 Hz tone completes exactly five turns between samples. All 100 readings catch the same point on the wave. Starting half a turn later shifts the average by 249 codes. At 49.9 Hz the program asserts that every reading matches a 0.1 Hz cosine sampled at the same rate and starting phase.

The fixture uses integer phase ticks for frequencies in tenths of a hertz and treats a quarter turn as an exact zero so floating point rounding at the midscale transition cannot create a spurious difference. The last row is a control for this single tone. Real clocks, analog front ends and interference spectra vary. Choose the sampling rate and analog anti-alias filter for the signal bandwidth and expected interference.

Created with OpenAI Codex assistance. All data are synthetic.
