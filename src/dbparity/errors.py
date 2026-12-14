"""Exceptions that map to a user-facing message and exit code 2."""


class DbParityError(Exception):
    """Base class: the message is safe to print (it never contains a password)."""


class InputError(DbParityError):
    """Invalid usage or input."""


class DatabaseError(DbParityError):
    """A database could not be reached or read."""


class SnapshotError(DbParityError):
    """A snapshot file is unreadable, invalid or has an unsupported version."""


class DialectMismatchError(DbParityError):
    """The two sides of a comparison use different database engines."""
