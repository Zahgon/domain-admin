# -*- coding: utf-8 -*-
"""
@File    : version_service.py
@Date    : 2022-11-02
@Author  : Peng Shiyu
"""
from __future__ import print_function, unicode_literals, absolute_import, division

from peewee import IntegrityError

from domain_admin.enums.version_enum import VersionEnum
from domain_admin.log import logger
from domain_admin.migrate import migrate

from domain_admin.model.version_model import VersionModel
from domain_admin.version import VERSION


def get_local_version():
    """
    获取本地最新版本号
    :return:
    """
    pass


def get_current_version():
    """
    获取当前版本号
    :return:
    """
    pass


def update_version():
    """
    版本升级
    :return:
    """
    pass
