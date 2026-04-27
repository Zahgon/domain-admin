# -*- coding: utf-8 -*-
"""
@File    : deploy_cert_api.py
@Date    : 2024-03-31
"""

from flask import g, request

from domain_admin.enums.role_enum import RoleEnum
from domain_admin.model.deploy_cert_model import DeployCertModel
from domain_admin.model.host_model import HostModel
from domain_admin.service import deploy_cert_service, auth_service
from domain_admin.utils.flask_ext.app_exception import DataNotFoundAppException
from domain_admin.utils.open_api import aliyun_oss_api


@auth_service.permission(role=RoleEnum.USER)
def get_deploy_list_by_cert_id():
    """
    获取列表
    :return:
    @since v1.6.20
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def add_deploy_cert():
    """
    添加详情
    :return:
    @since v1.6.20
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_deploy_cert_by_id():
    """
    更新详情
    :return:
    @since v1.6.20
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def delete_by_deploy_cert_id():
    """
    删除详情
    :return:
    @since v1.6.20
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def delete_by_deploy_cert_ids():
    """
    批量删除详情
    :return:
    @since v1.6.20
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_deploy_cert_by_id():
    """
    获取详情
    :return:
    @since v1.6.20
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def handle_deploy_cert():
    """
    部署证书
    @since v1.6.20
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_aliyun_endpoint_options():
    """
    阿里云endpoint
    :return:
    """
    pass
