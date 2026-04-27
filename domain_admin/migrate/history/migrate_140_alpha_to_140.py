# -*- coding: utf-8 -*-
"""
@File    : migrate_140_alpha_to_140.py
@Date    : 2023-06-14

cmd:
$ python domain_admin/migrate/migrate_136_to_140.py
"""
from __future__ import print_function, unicode_literals, absolute_import, division
from playhouse.migrate import migrate

from domain_admin.migrate import migrate_common
from domain_admin.model.address_model import AddressModel
from domain_admin.model.base_model import db
from domain_admin.model.domain_model import DomainModel
from domain_admin.model.notify_model import NotifyModel


def execute_migrate():
    """
    版本升级 1.4.0-alpha => 1.4.0
    :return:
    """
    pass
