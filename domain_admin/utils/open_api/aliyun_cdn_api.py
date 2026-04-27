# -*- coding: utf-8 -*-
"""
@File    : aliyun_cdn_api.py
@Date    : 2024-07-24
"""

from alibabacloud_cdn20180510 import models as cdn_20180510_models
from alibabacloud_cdn20180510.client import Client as Cdn20180510Client
from alibabacloud_tea_openapi import models as open_api_models
from alibabacloud_tea_util import models as util_models

from domain_admin.utils import uuid_util
from domain_admin.utils.open_api import aliyun_cas_api


def set_cdn_domain_ssl_certificate(
        access_key_id, access_key_secret,
        domain_name,
        cert_id, cert_name):
    """
    https://api.aliyun.com/api-tools/sdk/Cdn?spm=api-workbench.api_explorer.0.0.539f3761ceDHDv&version=2018-05-10&language=python-tea&tab=primer-doc
    :param access_key_id:
    :param access_key_secret:
    :param domain_name:
    :param cert_id:
    :return:
    """
    pass


def set_cdn_domain_cert(
        access_key_id, access_key_secret,
        domain,
        certificate, private_key):
    """
    先上传，再部署
    :param access_key_id:
    :param access_key_secret:
    :param domain:
    :param certificate:
    :param private_key:
    :return:
    """
    pass


def set_cdn_domain_ssl_certificate_v2(
        access_key_id, access_key_secret,
        domain_name,
        certificate, private_key
):
    """
    直接部署到CDN
    https://api.aliyun.com/api-tools/sdk/Cdn?spm=api-workbench.api_explorer.0.0.539f3761ceDHDv&version=2018-05-10&language=python-tea&tab=primer-doc
    :return:
    """
    pass
