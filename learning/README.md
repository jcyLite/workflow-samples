
## What happens if the last save fails?

Run `node resume.cjs` with Playwright and Chrome. This additional test opens the same local lesson three times at each of two desktop browser widths, 390 and 1152 CSS pixels.

1. The simulated LMS accepts the initial incomplete state and rejects the completion save. The lesson warns the learner, and stored progress stays incomplete.
2. Reopen the lesson and use Enter to activate the correct answer again. This time the LMS accepts completion.
3. Reopen the completed lesson. Its answer controls are disabled and it makes no additional status writes.

The fixture carries the saved status between launches. It models one failure policy. It cannot establish how a particular LMS handles a failed commit or certify keyboard accessibility.
