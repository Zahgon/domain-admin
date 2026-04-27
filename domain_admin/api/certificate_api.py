# -*- coding: utf-8 -*-
"""
@File    : certificate_api.py
@Date    : 2024-02-25
"""
import json

from flask import g, request
from peewee import SQL

from domain_admin.enums.deploy_status_enum import DeployStatusEnum
from domain_admin.enums.object_enum import ObjectEnum
from domain_admin.enums.role_enum import RoleEnum
from domain_admin.model.certificate_model import CertificateModel
from domain_admin.model.deploy_webhook_model import DeployWebhookModel
from domain_admin.service import certificate_service, auth_service
from domain_admin.utils.flask_ext.app_exception import AppException, DataNotFoundAppException, ForbiddenAppException


@auth_service.permission(role=RoleEnum.USER)
def get_certificate_list():
    """
    获取列表
    :return:
    @since v1.6.12
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def add_certificate():
    """
    添加
    :return:
    @since v1.6.12
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_certificate_by_id():
    """
    更新主机地址
    :return:
    @since v1.6.12
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def delete_certificate_by_id():
    """
    删除
    :return:
    @since v1.6.12
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def delete_certificate_by_ids():
    """
    批量删除
    :return:
    @since v1.6.12
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_certificate_by_id():
    """
    获取
    :return:
    @since v1.6.12
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def deploy_certificate_by_webhook():
    """
    通过webhook部署托管证书
    @since v1.6.52
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_deploy_webhook():
    """
    获取配置部署托管证书
    @since v1.6.52
    """
    pass
