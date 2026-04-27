# -*- coding: utf-8 -*-
from __future__ import print_function, unicode_literals, absolute_import, division
from flask import request, g

from domain_admin.config import ADMIN_USERNAME, TOKEN_KEY
from domain_admin.log import logger
from domain_admin.model.user_model import UserModel
from domain_admin.service import token_service
from domain_admin.utils.flask_ext.app_exception import UnauthorizedAppException, ForbiddenAppException

# 白名单
WHITE_LIST = [
    '/api/login',
    # 暂时不开放注册，安全起见先关闭
    '/api/register',
    '/api/getSystemVersion',
    # OIDC SSO endpoints
    '/api/oidc/login',
    '/api/oidc/callback',
    '/api/oidc/config',
]

# 仅管理账号可访问的接口
ADMIN_API_LIST = [
    # 全局配置管理
    # '/api/getAllSystemConfig',
    # '/api/updateSystemConfig',
    # '/api/getSystemEnvConfig',
    # '/api/getCronConfig',
    # '/api/updateCronConfig',

    # 用户管理
    # '/api/getUserList',
    # '/api/addUser',
    # '/api/updateUserStatus',
    # '/api/deleteUser'
    # '/api/resetUserPasswordUser'
]

API_PREFIX = '/api'


def parse_token():
    pass

    # root 权限 api
    # if request.path in ADMIN_API_LIST:
    #     user_row = UserModel.get_by_id(g.user_id)
    #
    #     if user_row.username != ADMIN_USERNAME:
    #         raise ForbiddenAppException()
