# -*- coding: utf-8 -*-
"""
@File    : dns_api.py
@Date    : 2023-07-29
"""
from flask import request, g
from playhouse.shortcuts import model_to_dict

from domain_admin.enums.dns_type_enum import DnsTypeEnum
from domain_admin.enums.role_enum import RoleEnum
from domain_admin.model.dns_model import DnsModel
from domain_admin.service import auth_service
from domain_admin.utils.flask_ext.app_exception import AppException, DataNotFoundAppException


@auth_service.permission(role=RoleEnum.USER)
def add_dns():
    """
    添加Dns
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_dns_by_id():
    """
    更新Dns
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_dns_by_id():
    """
    获取Dns
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def delete_dns_by_id():
    """
    移除Dns
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_dns_list():
    """
    Dns列表
    :return:
    """
    pass
