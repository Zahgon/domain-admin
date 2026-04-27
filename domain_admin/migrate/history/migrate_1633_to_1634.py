# -*- coding: utf-8 -*-
"""
@File    : migrate_1633_to_1634.py
@Date    : 2024-06-24

cmd:
$ python domain_admin/migrate/migrate_1633_to_1634.py
"""
from __future__ import print_function, unicode_literals, absolute_import, division

from domain_admin.migrate import migrate_common
from domain_admin.model.base_model import db
from domain_admin.model.issue_certificate_model import IssueCertificateModel, DeployStatusEnum


def execute_migrate():
    """
    版本升级 1.6.33 => 1.6.34
    :return:
    """
    pass
