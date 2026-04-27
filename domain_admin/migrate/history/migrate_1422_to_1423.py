# -*- coding: utf-8 -*-
"""
@File    : migrate_1422_to_1423.py
@Date    : 2023-06-30

cmd:
$ python domain_admin/migrate/migrate_1413_to_1414.py
"""
from __future__ import print_function, unicode_literals, absolute_import, division
from domain_admin.migrate import migrate_common
from domain_admin.model.base_model import db
from domain_admin.model.notify_model import NotifyModel


def execute_migrate():
    """
    版本升级 1.4.22 => 1.4.23
    :return:
    """
    pass
