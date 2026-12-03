# Smart Campus Room Availability Checker

Baseline Python rules for fictional room availability, imported from the earlier Smart Campus practice. Times are integer minutes after midnight. The checker evaluates a request without modifying existing bookings.

## Requirements

Python 3.9 or later. No third-party packages.

## Run

```sh
python3 demo.py --start 660 --duration 121 --now 540
```

The baseline prints only `Unavailable.` for a rejected request.

## Tests

```sh
python3 -m unittest -v
python3 -m compileall -q booking.py demo.py test_booking.py
```

The acceptance rules are: future times within 0-1440, duration no more than 120 minutes, unblocked room, and no overlaps. Touching booking endpoints are allowed.
