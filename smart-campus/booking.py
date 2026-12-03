"""Deterministic availability rules for fictional campus room bookings."""

MAX_DURATION_MINUTES = 120
DAY_END_MINUTES = 1440


def booking_reason(start, end, now, blocked, existing):
    """Return a user-facing rejection reason, or None when the request is valid.

    Times are integer minutes after midnight. Existing bookings are read-only.
    Check ordering is deliberate: malformed times and past starts are reported
    before duration, followed by room state and booking conflicts.
    """
    if (not isinstance(start, int) or isinstance(start, bool)
            or not isinstance(end, int) or isinstance(end, bool)
            or not isinstance(now, int) or isinstance(now, bool)):
        return "Enter start, end, and current time as whole minutes."

    if not (0 <= start < end <= DAY_END_MINUTES):
        return "Enter a valid time range: start must be before end, within the day."

    if start <= now:
        return "Start time must be later than the current time."

    duration = end - start
    if duration > MAX_DURATION_MINUTES:
        return (
            f"This request is {duration} minutes; the maximum booking length "
            f"is {MAX_DURATION_MINUTES} minutes."
        )

    if blocked:
        return "This room is blocked and cannot be booked."

    for existing_start, existing_end in existing:
        if start < existing_end and existing_start < end:
            return "This time overlaps an existing booking."

    return None


def availability_message(start, end, now, blocked, existing):
    """Return Available or a clear Unavailable message without changing data."""
    reason = booking_reason(start, end, now, blocked, existing)
    return "Available." if reason is None else f"Unavailable: {reason}"


def can_book(start, end, now, blocked, existing):
    """Keep the original boolean API and all prior booking decisions."""
    return booking_reason(start, end, now, blocked, existing) is None
