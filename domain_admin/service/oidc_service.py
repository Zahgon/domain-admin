# -*- coding: utf-8 -*-
"""
oidc_service.py
OpenID Connect 单点登录服务
"""
from __future__ import print_function, unicode_literals, absolute_import, division

from authlib.integrations.flask_client import OAuth
from flask import url_for

from domain_admin.log import logger
from domain_admin.model.user_model import UserModel
from domain_admin.service import token_service
from domain_admin.utils.flask_ext.app_exception import AppException

# OAuth 实例
oauth = OAuth()


def init_oidc(app):
    """
    初始化 OIDC OAuth 客户端
    :param app: Flask 应用实例
    """
    pass
        # 优雅降级 - 不让应用崩溃


def is_oidc_enabled():
    """
    检查 OIDC 是否启用
    :return: bool
    """
    pass


def get_oidc_config():
    """
    Get OIDC configuration from environment variables
    :return: dict with keys: issuer_url, client_id, client_secret, scopes
    """
    pass


def get_authorization_url():
    """
    生成授权 URL 并重定向
    :return: Flask redirect response
    """
    pass


def handle_callback():
    """
    处理 OIDC 回调
    :return: JWT token
    """
    pass


def process_oidc_user(userinfo):
    """
    处理 OIDC 用户信息，创建或更新用户
    :param userinfo: OIDC 用户信息
    :return: JWT token
    """
    pass
