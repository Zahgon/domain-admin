# -*- coding: utf-8 -*-
"""
@File    : migrate_1673_to_1674.py
@Date    : 2025-12-22

cmd:
$ python domain_admin/migrate/migrate_1673_to_1674.py
"""
from __future__ import print_function, unicode_literals, absolute_import, division

from domain_admin.migrate import migrate_common
from domain_admin.model.base_model import db
from domain_admin.model.host_model import HostModel
from domain_admin.model.issue_certificate_model import IssueCertificateModel


def execute_migrate():
    """
    版本升级 v1.6.73 => v1.6.74
    :return:
    """
    pass
