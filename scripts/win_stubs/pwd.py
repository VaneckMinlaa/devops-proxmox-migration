"""Minimal pwd stub for Windows ansible lab."""


class struct_passwd:
    def __init__(self, pw_name="user", pw_passwd="x", pw_uid=1000, pw_gid=1000, pw_gecos="", pw_dir="/", pw_shell="/bin/bash"):
        self.pw_name = pw_name
        self.pw_passwd = pw_passwd
        self.pw_uid = pw_uid
        self.pw_gid = pw_gid
        self.pw_gecos = pw_gecos
        self.pw_dir = pw_dir
        self.pw_shell = pw_shell


def getpwuid(uid):
    return struct_passwd(pw_uid=uid)


def getpwnam(name):
    return struct_passwd(pw_name=name)


def getpwall():
    return [struct_passwd()]
