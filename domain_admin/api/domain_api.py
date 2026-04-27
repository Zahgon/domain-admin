# -*- coding: utf-8 -*-
"""
由于历史原因，domain指代 SSL证书的域名
"""
from __future__ import print_function, unicode_literals, absolute_import, division

from operator import itemgetter

from flask import request, g
from playhouse.shortcuts import model_to_dict, fn

from domain_admin.enums.operation_enum import OperationEnum
from domain_admin.enums.role_enum import RoleEnum
from domain_admin.enums.ssl_type_enum import SSLTypeEnum
from domain_admin.model.address_model import AddressModel
from domain_admin.model.domain_info_model import DomainInfoModel
from domain_admin.model.domain_model import DomainModel
from domain_admin.model.group_model import GroupModel
from domain_admin.model.group_user_model import GroupUserModel
from domain_admin.service import async_task_service, domain_info_service, group_service, operation_service, auth_service
from domain_admin.service import domain_service
from domain_admin.service import file_service
from domain_admin.utils import datetime_util, domain_util
from domain_admin.utils.cert_util import cert_consts
from domain_admin.utils.flask_ext.app_exception import AppException, DataNotFoundAppException, ForbiddenAppException


@auth_service.permission(role=RoleEnum.USER)
@operation_service.operation_log_decorator(
    model=DomainModel,
    operation_type_id=OperationEnum.CREATE
)
def add_domain():
    """
    添加域名
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
@operation_service.operation_log_decorator(
    model=DomainModel,
    operation_type_id=OperationEnum.UPDATE
)
def update_domain_by_id():
    """
    更新数据
    id domain alias group_id notify_status
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_domain_expire_monitor_by_id():
    """
    更新监控状态
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
@operation_service.operation_log_decorator(
    model=DomainModel,
    operation_type_id=OperationEnum.UPDATE,
    primary_key='domain_id'
)
def update_domain_field_by_id():
    """
    更新单个数据
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_domain_field_by_ids():
    """
    批量更新单个字段值
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
@operation_service.operation_log_decorator(
    model=DomainModel,
    operation_type_id=OperationEnum.DELETE,
    primary_key='id'
)
def delete_domain_by_id():
    """
    删除
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
@operation_service.operation_log_decorator(
    model=DomainModel,
    operation_type_id=OperationEnum.BATCH_DELETE,
    primary_key='ids'
)
def delete_domain_by_ids():
    """
    批量删除
    @since v1.2.16
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_domain_by_id():
    """
    获取
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_all_domain_cert_info():
    """
    更新所有域名证书信息
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_all_domain_cert_info_of_user():
    """
    更新当前用户的所有域名信息
    :return:
    """
    pass
    # async_task_service.submit_task(fn=domain_service.update_all_domain_cert_info_of_user, user_id=current_user_id)


@auth_service.permission(role=RoleEnum.USER)
def update_domain_row_info_by_id():
    """
    更新域名关联的证书信息
    :return:
    @since v1.3.1
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_all_domain_list_of_user():
    """
    获取用户的所有域名数据
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def import_domain_from_file():
    """
    从文件导入域名
    支持 txt 和 csv格式
    :return:
    """
    pass
    # async_task_service.submit_task(fn=domain_service.update_all_domain_cert_info_of_user, user_id=current_user_id)


@auth_service.permission(role=RoleEnum.USER)
def export_domain_file():
    """
    导出域名文件
    csv格式
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def domain_relation_group():
    """
    分组关联域名
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_domain_list():
    """
    获取域名列表
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_domain_group_filter():
    """
    获取证书分组筛选器
    :return:
    """
    pass
