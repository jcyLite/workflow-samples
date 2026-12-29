# A five-tick timeout across zero

Run this synthetic C11 fixture on the host.

```sh
cc -std=c11 -Wall -Wextra -Werror -pedantic check.c -o check
./check
```

The first column is a simulated 32-bit counter. The naive column compares it directly with a wrapped deadline. The last column measures elapsed time in the counter's width. With a start of 4294967293 and a delay of five ticks, the first true elapsed result should occur at tick 2.

The exercise checks seven consecutive samples, two boundary cases and a separate 8-bit model against an unwrapped reference. The reduced model enumerates all start, age and delay values from 0 through 255. It does not exhaust the 32-bit space. A poll must observe expiration before a full cycle elapses from the start. A reset or missed cycle is indistinguishable from a younger counter value without additional state.

AI-assisted host test only. It assumes coherent tick reads and makes no claims about a board, interrupts or clock accuracy.
