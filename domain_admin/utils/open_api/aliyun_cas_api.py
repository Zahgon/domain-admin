# -*- coding: utf-8 -*-
"""
@File    : aliyun_cas_api.py
@Date    : 2024-07-24
"""

from alibabacloud_cas20200407 import models as cas_20200407_models
from alibabacloud_cas20200407.client import Client as cas20200407Client
from alibabacloud_tea_openapi import models as open_api_models
from alibabacloud_tea_util import models as util_models

from domain_admin.utils import uuid_util


def upload_user_certificate(
        access_key_id, access_key_secret,
        cert_name, cert, key
):
    """
    上传证书
    @return: cert_id
    @throws Exception

    https://api.aliyun.com/api-tools/sdk/cas?spm=api-workbench.api_explorer.0.0.74935d8cS3kyPm&version=2020-04-07&language=python-tea&tab=primer-doc
    """
    pass
