"""Minimal fcntl stub for running ansible-core on Windows (lab only)."""

LOCK_SH = 1
LOCK_EX = 2
LOCK_NB = 4
LOCK_UN = 8
F_GETFL = 3
F_SETFL = 4
F_SETLK = 6
F_SETLKW = 7
F_GETFD = 1
F_SETFD = 2
FD_CLOEXEC = 1


def flock(fd, op):
    return None


def lockf(fd, cmd, len=0, start=0, whence=0):
    return None


def ioctl(fd, request, arg=0, mutate_flag=True):
    return 0


def fcntl(fd, cmd, arg=0):
    return 0
