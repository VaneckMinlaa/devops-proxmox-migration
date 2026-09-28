"""Minimal termios stub for running ansible-core on Windows (lab only)."""

TCSADRAIN = 1
TCSAFLUSH = 2
TCSANOW = 0
ECHO = 8
ICANON = 2
ISIG = 1
VMIN = 6
VTIME = 5
NCCS = 32


def tcgetattr(fd):
    return [[0] * 4, [0] * NCCS]


def tcsetattr(fd, when, attributes):
    return None


def set_blocking(fd, blocking):
    return None
