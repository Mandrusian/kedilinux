#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.

from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools


def build():
    shelltools.system("cargo build --release --locked")


def install():
    pisitools.dobin("target/release/zuiwm")
    pisitools.dobin("scripts/startzui")
    pisitools.insinto("/usr/share/xsessions", "data/zuiwm.desktop")
    pisitools.dodoc("LICENSE", "README.md")
