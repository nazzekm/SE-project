def can_book(start, end, now, blocked, existing):
    # AC1: Valid time interval and start must be in the future.
    if not (0 <= start < end <= 1440) or start <= now:
        return False

    # AC2: Booking duration must be at most 120 minutes.
    if end - start > 120:
        return False

    # AC3: The room must not be blocked.
    if blocked:
        return False

    # AC4: The booking must not overlap an existing booking.
    for existing_start, existing_end in existing:
        if start < existing_end and existing_start < end:
            return False

    # AC5: All conditions are satisfied.
    return True