# -*- coding: utf-8 -*-
"""
@File    : migrate_1520_to_1521.py
@Date    : 2023-08-30

cmd:
$ python domain_admin/migrate/migrate_1520_to_1521.py
"""
from __future__ import print_function, unicode_literals, absolute_import, division

from domain_admin.migrate import migrate_common
from domain_admin.model.base_model import db
from domain_admin.model.domain_model import DomainModel


def execute_migrate():
    """
    版本升级 1.5.20 => 1.5.21
    :return:
    """
    pass
