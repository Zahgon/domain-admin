# -*- coding: utf-8 -*-
"""
system_service.py
"""
from __future__ import print_function, unicode_literals, absolute_import, division
from domain_admin.config import PROMETHEUS_KEY
from domain_admin.enums.config_key_enum import ConfigKeyEnum
from domain_admin.model.system_model import SystemModel
from domain_admin.utils import md5_util, secret_util
from domain_admin.utils.flask_ext.app_exception import AppException


def get_system_config():
    """
    获取系统配置
    :return:
    """
    pass


def get_config(key):
    pass


def check_email_config(config):
    pass


def get_email_config():
    pass


def init_system_config(app):
    """
    初始化全局常量配置
    :param app:
    :return:
    """
    pass
