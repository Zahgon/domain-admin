# -*- coding: utf-8 -*-
"""
address_api.py
"""

from __future__ import print_function, unicode_literals, absolute_import, division
from flask import request, g
from playhouse.shortcuts import model_to_dict

from domain_admin.enums.role_enum import RoleEnum
from domain_admin.model.address_model import AddressModel
from domain_admin.model.domain_model import DomainModel
from domain_admin.service import domain_service, auth_service
from domain_admin.utils.flask_ext.app_exception import AppException, DataNotFoundAppException, ForbiddenAppException


@auth_service.permission(role=RoleEnum.USER)
def get_address_list_by_domain_id():
    """
    通过域名获取关联的主机地址列表
    :return:
    @since v1.3.1
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def add_address():
    """
    添加主机地址
    :return:
    @since v1.3.1
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def delete_address_by_id():
    """
    删除主机地址
    :return:
    @since v1.3.1
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def delete_address_by_ids():
    """
    批量删除主机地址
    :return:
    @since v1.4.4
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_address_by_id():
    """
    获取主机地址
    :return:
    @since v1.3.1
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_address_by_id():
    """
    更新主机地址
    :return:
    @since v1.3.1
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_address_list_info_by_domain_id():
    """
    更新主机地址信息
    :return:
    @since v1.3.1
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_address_row_info_by_id():
    """
    更新主机地址信息
    :return:
    @since v1.3.1
    """
    pass
