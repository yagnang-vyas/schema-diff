"""Exceptions that map to a user-facing message and exit code 2."""


class DbDriftError(Exception):
    """Base class: the message is safe to print (it never contains a password)."""


class InputError(DbDriftError):
    """Invalid usage or input."""


class DatabaseError(DbDriftError):
    """A database could not be reached or read."""


class SnapshotError(DbDriftError):
    """A snapshot file is unreadable, invalid or has an unsupported version."""


class DialectMismatchError(DbDriftError):
    """The two sides of a comparison use different database engines."""
