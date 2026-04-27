# -*- coding: utf-8 -*-
"""
@File    : tencentcloud_domain_api.py
@Date    : 2024-06-28
"""

import json

from tencentcloud.common import credential
from tencentcloud.common.profile.client_profile import ClientProfile
from tencentcloud.common.profile.http_profile import HttpProfile
from tencentcloud.common.exception.tencent_cloud_sdk_exception import TencentCloudSDKException
from tencentcloud.dnspod.v20210323 import dnspod_client, models


def add_domain_record(
        access_key_id, access_key_secret,
        domain_name, record_key, record_type, record_value
):
    """
    https://cloud.tencent.com/document/api/1427/56180
    :param access_key_id:
    :param access_key_secret:
    :param domain_name:
    :param record_key:
    :param record_type:
    :param record_value:
    :return:
    """
    pass
