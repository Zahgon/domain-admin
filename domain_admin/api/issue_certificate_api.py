# -*- coding: utf-8 -*-
"""
@File    : issue_certificate_api.py
@Date    : 2023-07-23
"""
import json

import requests
from flask import g, request
from playhouse.shortcuts import model_to_dict, chunked

from domain_admin.enums.role_enum import RoleEnum
from domain_admin.model.dns_model import DnsModel
from domain_admin.model.domain_model import DomainModel
from domain_admin.model.host_model import HostModel
from domain_admin.model.issue_certificate_model import IssueCertificateModel, ChallengeDeployTypeEnum, \
    SSLDeployTypeEnum, DeployStatusEnum
from domain_admin.service import issue_certificate_service, auth_service
from domain_admin.utils import ip_util, domain_util, fabric_util, datetime_util, validate_util
from domain_admin.utils.acme_util.challenge_type import ChallengeType
from domain_admin.utils.acme_util.key_type_enum import KEY_TYPE_OPTIONS, KeyTypeEnum
from domain_admin.utils.acme_util.directory_type_enum import DIRECTORY_URL_OPTIONS, DirectoryTypeEnum
from domain_admin.utils.flask_ext.app_exception import AppException, DataNotFoundAppException
from domain_admin.utils.open_api import aliyun_domain_api
from domain_admin.utils.open_api.aliyun_domain_api import RecordTypeEnum


@auth_service.permission(role=RoleEnum.USER)
def issue_certificate():
    """
    发起申请
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def verify_certificate():
    """
    通知验证
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_certificate_challenges():
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_domain_host():
    pass


@auth_service.permission(role=RoleEnum.USER)
def deploy_verify_file():
    """
    部署验证文件
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def deploy_certificate_file():
    """
    ssh方式部署证书文件
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def renew_certificate():
    """
    发起申请
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_issue_certificate_list():
    """
    发起申请
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_issue_certificate_by_id():
    """
    获取
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def delete_issue_certificate_by_id():
    """
    获取
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def delete_certificate_by_batch():
    """
    批量删除
    @since v1.2.16
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def renew_issue_certificate_by_id():
    """
    手动续期SSL证书
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_allow_commands():
    """
    命令白名单
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def notify_web_hook():
    """
    用户调用webhook
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def deploy_cert_to_oss():
    """
    部署证书到阿里云oss
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def deploy_cert_to_cdn():
    """
    部署证书到阿里云cdn
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def deploy_cert_to_dcdn():
    """
    部署证书到阿里云dcdn
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def add_dns_domain_record():
    """
    添加dns记录
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_row_auto_renew():
    """
    修改自动更新字段
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_issue_certificate_options():
    """
    获取常量
    :return:
    """
    pass
