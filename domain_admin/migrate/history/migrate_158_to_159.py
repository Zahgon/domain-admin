# -*- coding: utf-8 -*-
"""
@File    : migrate_158_to_159.py
@Date    : 2023-06-30

cmd:
$ python domain_admin/migrate/migrate_158_to_159.py
"""
from __future__ import print_function, unicode_literals, absolute_import, division

from domain_admin.migrate import migrate_common
from domain_admin.model.base_model import db
from domain_admin.model.domain_info_model import DomainInfoModel
from domain_admin.model.issue_certificate_model import IssueCertificateModel
from domain_admin.model.user_model import UserModel


def execute_migrate():
    """
    版本升级 1.5.8 => 1.5.9
    :return:
    """
    pass
