# -*- coding: utf-8 -*-
"""
domain_info_api.py
"""
from __future__ import print_function, unicode_literals, absolute_import, division

import json
from datetime import datetime
from operator import itemgetter

from flask import request, g
from peewee import fn
from playhouse.shortcuts import model_to_dict

from domain_admin.enums.operation_enum import OperationEnum
from domain_admin.enums.role_enum import RoleEnum
from domain_admin.model.domain_info_model import DomainInfoModel
from domain_admin.model.domain_model import DomainModel
from domain_admin.model.group_model import GroupModel
from domain_admin.model.group_user_model import GroupUserModel
from domain_admin.service import domain_info_service, async_task_service, file_service, group_service, \
    operation_service, group_user_service, domain_service, common_service, domain_icp_service, tag_service, auth_service
from domain_admin.utils import domain_util, time_util, icp_util
from domain_admin.utils.flask_ext.app_exception import AppException, DataNotFoundAppException
from domain_admin.utils.open_api import crtsh_api


@auth_service.permission(role=RoleEnum.USER)
@operation_service.operation_log_decorator(
    model=DomainInfoModel,
    operation_type_id=OperationEnum.CREATE,
    primary_key='domain_info_id'
)
def add_domain_info():
    """
    添加域名
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
@operation_service.operation_log_decorator(
    model=DomainInfoModel,
    operation_type_id=OperationEnum.UPDATE,
    primary_key='domain_info_id'
)
def update_domain_info_by_id():
    """
    更新数据
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
@operation_service.operation_log_decorator(
    model=DomainInfoModel,
    operation_type_id=OperationEnum.UPDATE,
    primary_key='domain_info_id'
)
def update_domain_info_field_by_id():
    """
    更新单个数据
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
@operation_service.operation_log_decorator(
    model=DomainInfoModel,
    operation_type_id=OperationEnum.DELETE,
    primary_key='domain_info_id'
)
def delete_domain_info_by_id():
    """
    删除
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
@operation_service.operation_log_decorator(
    model=DomainInfoModel,
    operation_type_id=OperationEnum.BATCH_DELETE,
    primary_key='domain_info_ids'
)
def delete_domain_info_by_ids():
    """
    批量删除
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_domain_info_by_id():
    """
    获取
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_domain_info_row_by_id():
    """
    更新当前行的域名信息
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_all_domain_info_of_user():
    """
    更新当前用户的域名信息
    :return:
    """
    pass
    # async_task_service.submit_task(fn=domain_info_service.update_all_domain_info_of_user, user_id=current_user_id)


@auth_service.permission(role=RoleEnum.USER)
def update_all_domain_icp_of_user():
    """
    更新当前用户的域名icp信息
    :return:
    """
    pass

    # async_task_service.submit_task(fn=domain_info_service.update_all_domain_icp_of_user, user_id=current_user_id)


@auth_service.permission(role=RoleEnum.USER)
def update_domain_row_icp():
    """
    更新当前域名icp信息
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def import_domain_info_from_file():
    """
    从文件导入域名
    支持格式: txt、xlsx、csv
    :return:
    """
    pass
    # async_task_service.submit_task(fn=domain_info_service.update_all_domain_info_of_user, user_id=current_user_id)


@auth_service.permission(role=RoleEnum.USER)
def export_domain_info_file():
    """
    导出域名文件
    csv格式
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_domain_info_list():
    """
    获取域名列表
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_domain_info_group_filter():
    """
    获取域名分组筛选器
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_icp():
    """
    查询icp信息
    """
    domain = request.json['domain']

    # 解析域名
    resolve_domain = domain_util.parse_domain(domain)

    item = domain_icp_service.get_domain_icp(resolve_domain)

    if not item:
        raise AppException('没有查到icp信息')

    res = item.to_dict()
    res['resolve_domain'] = resolve_domain

    return res


@auth_service.permission(role=RoleEnum.USER)
def get_sub_domain_cert():
    """
    获取子域证书列表
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def auto_import_subdomain_by_ids():
    """
    批量导入子域证书
    @since v1.6.30
    :return:
    """
    pass
