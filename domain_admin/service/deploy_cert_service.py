# -*- coding: utf-8 -*-
"""
@File    : deploy_cert_service.py
@Date    : 2024-03-31
"""
import traceback

from domain_admin.enums.deploy_status_enum import DeployStatusEnum
from domain_admin.log import logger
from domain_admin.model.certificate_model import CertificateModel
from domain_admin.model.deploy_cert_model import DeployCertModel
from domain_admin.model.host_model import HostModel
from domain_admin.service import issue_certificate_service
from domain_admin.utils import datetime_util


def load_cert_deploy_host(lst):
    """
    @since v1.6.20
    :param lst:
    :return:
    """
    pass


def handle_deploy_cert(deploy_cert_row):
    """
    根据配置信息部署证书
    @since v1.6.20
    :param deploy_cert_row: DeployCertModel
    :return:
    """
    pass
