# -*- coding: utf-8 -*-
"""
@File    : domain_icp_service.py
@Date    : 2024-01-31
@Author  : Peng Shiyu
"""
import traceback
from datetime import datetime, timedelta

from domain_admin.model.domain_icp_model import DomainIcpModel
from domain_admin.utils import icp_util
from domain_admin.utils.icp_util.icp_item import ICPItem

from domain_admin.log import logger


def get_domain_icp(domain):
    """
    获取域名icp数据
    :param domain:
    :return: ICPItem / None
    """
    pass
