# Smart Campus Room Availability Checker

Practice #13 adapts the Python checker from the earlier Smart Campus exercise. The change improves feedback for a request longer than 120 minutes; the original booking decisions, fictional bookings, and read-only behavior are preserved.

## Requirements

Python 3.9 or later. No third-party packages are needed.

## Run the checker

From this directory:

```sh
python3 demo.py --start 660 --duration 121 --now 540
```

Expected output:

```text
Unavailable: This request is 121 minutes; the maximum booking length is 120 minutes.
```

The sample room contains fictional bookings at minutes 600–660 and 900–960. The checker never creates or modifies bookings.

## Run tests

```sh
python3 -m unittest -v
python3 -m compileall -q booking.py demo.py test_booking.py
```

The test suite keeps the original 13 booking-rule cases and adds four feedback and regression cases, including the 120/121-minute boundary.
