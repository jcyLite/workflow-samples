# Quote follow-up lab

[Watch the 24-second demo](https://raw.githubusercontent.com/jcyLite/workflow-samples/main/routing/replay.mp4) · [Source](index.html) · [Browser checks](check.cjs)

![Only the third quote enters the outbox](preview.png)

Open index.html locally and press **Next event**. A reply and a booking stop two reminders. The third enters a simulated outbox once, even if the timer runs again. A later reply stops future reminders.

This is an in-memory example with synthetic events. The video uses six verified Chrome screenshots, each held for four seconds. Run `node check.cjs` with Playwright and Chrome installed to recreate the frames. No CRM, telephone system or messaging provider is connected.

In a deployed workflow, store the latest status and unique reminder keys durably. Recheck eligibility before sending. A local replay cannot guarantee what an external provider will do after a timeout.
