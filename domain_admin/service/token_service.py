# -*- coding: utf-8 -*-
"""
token_service.py
"""
from __future__ import print_function, unicode_literals, absolute_import, division
from datetime import datetime, timedelta

import jwt
from flask import current_app

from domain_admin.config import SECRET_KEY, TOKEN_EXPIRE_DAYS
from domain_admin.enums.config_key_enum import ConfigKeyEnum
from domain_admin.utils.flask_ext.app_exception import ForbiddenAppException, AppException


def encode_token(payload):
    """
    获取token
    :param payload: dict
    :return: byte
    """
    pass


def decode_token(token):
    """
    验证并解析token
    :param token: str
    :return:  dict
    """
    pass


if __name__ == '__main__':
    data = {'name': 'Tom'}
    w = encode_token(data)
    print(w)

    print(decode_token(w))
