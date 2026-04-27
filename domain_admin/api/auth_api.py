# -*- coding: utf-8 -*-
from __future__ import print_function, unicode_literals, absolute_import, division
from flask import request

from domain_admin import config
from domain_admin.service import auth_service
from domain_admin.utils.flask_ext.app_exception import AppException


def login():
    """
    用户登录
    """
    pass


def login_by_email():
    """
    邮箱登录
    """
    pass


def send_code():
    """
    发送验证码
    """
    pass
