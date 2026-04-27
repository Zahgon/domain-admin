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
    try:
        if not is_oidc_enabled():
            logger.info("OIDC 单点登录未启用，跳过初始化")
            return

        # 初始化 OAuth
        oauth.init_app(app)

        # 获取配置
        config = get_oidc_config()
        client_id = config.get('client_id')
        client_secret = config.get('client_secret')
        issuer_url = config.get('issuer_url')
        scopes = config.get('scopes', 'openid profile email')

        if not all([client_id, client_secret, issuer_url]):
            logger.warning("OIDC 配置不完整，跳过初始化")
            return

        # 注册 OIDC 客户端（authlib 会自动存储，可通过 oauth.oidc 访问）
        oauth.register(
            name='oidc',
            client_id=client_id,
            client_secret=client_secret,
            server_metadata_url=f"{issuer_url}/.well-known/openid-configuration",
            client_kwargs={
                'scope': scopes
            }
        )

        logger.info("OIDC OAuth 客户端初始化成功")

    except Exception as e:
        logger.error(f"OIDC 初始化失败: {str(e)}")
        # 优雅降级 - 不让应用崩溃


def is_oidc_enabled():
    """
    检查 OIDC 是否启用
    :return: bool
    """
    from domain_admin.config import OIDC_ENABLED
    return OIDC_ENABLED


def get_oidc_config():
    """
    Get OIDC configuration from environment variables
    :return: dict with keys: issuer_url, client_id, client_secret, scopes
    """
    from domain_admin.config import (
        OIDC_ISSUER_URL, OIDC_CLIENT_ID, OIDC_CLIENT_SECRET, OIDC_SCOPES,
        OIDC_AUTO_CREATE_USER_ROLE, OIDC_AUTO_CREATE_USER_STATUS
    )

    return {
        'issuer_url': OIDC_ISSUER_URL,
        'client_id': OIDC_CLIENT_ID,
        'client_secret': OIDC_CLIENT_SECRET,
        'scopes': OIDC_SCOPES,
        'auto_create_user_role': OIDC_AUTO_CREATE_USER_ROLE,
        'auto_create_user_status': OIDC_AUTO_CREATE_USER_STATUS
    }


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
