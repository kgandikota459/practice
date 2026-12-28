# Fieldtrip · Guide dashboard

Fieldtrip runs guided walking tours. Guides use their dashboard to see upcoming departures, review the roster for a walk, and check in groups at the meeting point.

Each booking covers a group traveling under one lead guest. The booking team manages cancellations and the waiting list separately. Guides can download their schedule for offline use.

The web layer supplies the signed-in guide and handles file downloads. The example uses fictional data and an in-memory store. Dates use the local time of the tour operator.

## Local setup

Use Python 3.10 or later. From the project directory, run `python3 -m unittest -v`. The project uses only the standard library.
