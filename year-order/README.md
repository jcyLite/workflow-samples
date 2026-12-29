# Can a later file sort first?

![Two records in filename order](preview.png)

Download [index.html](index.html) and open it offline. Try each sorting option with a keyboard or a pointer.

The year after 9999 is written as `+010000` by [JavaScript's ISO date formatter](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toISOString). In a plain code-unit comparison the plus sign comes before the digit 9. The timestamps are accurate even when the listing is backwards.

The time option compares epoch milliseconds. The last option builds a separate display key for this archive, with fixed-width nonnegative years, UTC and identical precision. Neither alphabetical order in every file manager nor the behaviour of every calendar can be inferred from this test.

The two beacon records are fictional. OpenAI Codex assisted with the text, code and local Chrome tests.
