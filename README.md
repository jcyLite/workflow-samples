# Workflow samples

Small, reproducible examples with synthetic data. Created with AI assistance and tested locally.

## Receiving practice

[Source PDF](learning/source.pdf) · [SCORM 1.2 sample ZIP](learning/receiving.zip) · [Test script](learning/check.cjs)

A matching total can hide two inventory errors. The exercise gives feedback on a wrong choice and records completion on the correct one.

![Receiving practice preview](learning/preview.png)

Open the extracted index.html for a standalone preview. Import the ZIP into a SCORM 1.2 test environment to check the integration before deployment. The local test used Chrome and a mock API. It covers a new attempt, a completed relaunch, a failed commit and a standalone preview. This is a demonstration, not a certified package.

To reproduce the sample, run `python source.py` then `python course.py` from the learning directory with ReportLab, pypdf, pypdfium2 and Pillow installed. The conversion uses the known layout of this particular PDF. Run `node check.cjs` with Playwright and Chrome installed to check the lesson.

## Quote follow-up lab

[Video, source and browser checks](routing/) for stopping scheduled reminders after a reply or booking.

## Single-slot booking

[HTTP concurrency test](slots/) for competing requests, retries and conflicting request IDs.

## Stay comparison

[Mobile and desktop example](stays/) with a one-time fee, enquiry preview and 24 browser checks.

## Campaign handoff

[Browser checks](campaign/) for a shop link, including encoded campaign names and responsive layout.

## Product imports

[Product CSV validation](catalog/) with duplicate, price and stock checks before publishing a listing.

## Invoice and receipts

[Quantity reconciliation](receipts/) across split deliveries, retries and a changed receipt line.

## Grocery feeds

[Check package sizes](packs/) while keeping the pack count separate from total weight.

## Parts catalogue

[Supplier part numbers](parts/) with manufacturer-specific review keys, leading zeros and collisions.

## Support inbox

[Bilingual triage](triage/) separates intent from follow-up eligibility across handoffs and retries.

## Print workshop

[Responsive first screen](folio/) with an original SVG, keyboard checks and three Chrome screenshots.

## Delivery tracking

[Replay a single-store order](dispatch/) with early, repeated, conflicting and late courier events.

## Release QA

[Compare a filtered view to its downloaded CSV](release/) across a broken and corrected example. [QA project CV](QA-profile.md)

## Swift search

[Replay a repeated query](search-order/) to see why comparing search text can accept an old response.

## CSV splitting

[Test a multiline cell on a part boundary](csv-parts/) with JavaScript in Chrome and a second parser in Python.

## Event spaces

[Courtyard seating planner](courtyard/) with a responsive room plan, capacity checks and keyboard interaction.
