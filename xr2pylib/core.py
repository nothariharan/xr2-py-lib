"""Text box helpers."""


def kit_pad(s, n):
    """Left-pad s."""
    return s.rjust(n)


def kit_wrap(s):
    """Bracket s."""
    return "[" + s + "]"


def kit_trim(s):
    """Strip s."""
    return s.strip()


def kit_box(s):
    """Same-repo calls."""
    return kit_wrap(kit_pad(s, 2))
