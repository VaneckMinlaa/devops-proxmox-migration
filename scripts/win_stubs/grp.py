"""Minimal grp stub for Windows ansible lab."""


class struct_group:
    def __init__(self, gr_name="users", gr_passwd="x", gr_gid=1000, gr_mem=None):
        self.gr_name = gr_name
        self.gr_passwd = gr_passwd
        self.gr_gid = gr_gid
        self.gr_mem = gr_mem or []


def getgrgid(gid):
    return struct_group(gr_gid=gid)


def getgrnam(name):
    return struct_group(gr_name=name)


def getgrall():
    return [struct_group()]
