# -*- coding: utf-8 -*-
"""
oidc_api.py
OpenID Connect API 端点
"""
from __future__ import print_function, unicode_literals, absolute_import, division

from flask import redirect

from domain_admin.service import oidc_service
from domain_admin.utils.flask_ext.app_exception import AppException


def oidc_config():
    """
    获取 OIDC 配置信息
    返回给前端，用于判断是否显示 OIDC 登录按钮
    """
    pass


def oidc_login():
    """
    发起 OIDC 登录
    重定向到 OIDC 提供商的授权页面
    """
    pass


def oidc_callback():
    """
    OIDC 回调端点
    处理 OIDC 提供商的回调，完成登录
    """
    pass
