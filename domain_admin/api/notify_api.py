# -*- coding: utf-8 -*-
"""
@File    : notify_api.py
@Date    : 2022-10-14
@Author  : Peng Shiyu
"""
from __future__ import print_function, unicode_literals, absolute_import, division
import json
import random
import traceback
from datetime import datetime, timedelta

from flask import request, g
from playhouse.shortcuts import model_to_dict

from domain_admin.enums.operation_enum import OperationEnum
from domain_admin.enums.role_enum import RoleEnum
from domain_admin.enums.status_enum import StatusEnum
from domain_admin.log import logger
from domain_admin.model.group_model import GroupModel
from domain_admin.model.notify_model import NotifyModel
from domain_admin.service import notify_service, operation_service, auth_service
from domain_admin.utils import datetime_util
from domain_admin.utils.flask_ext.app_exception import DataNotFoundAppException


@auth_service.permission(role=RoleEnum.USER)
def get_notify_list_of_user():
    """
    获取用户通知配置
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
@operation_service.operation_log_decorator(
    model=NotifyModel,
    operation_type_id=OperationEnum.CREATE,
    primary_key='id'
)
def add_notify():
    """
    添加用户通知配置
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
@operation_service.operation_log_decorator(
    model=NotifyModel,
    operation_type_id=OperationEnum.DELETE,
    primary_key='notify_id'
)
def delete_notify_by_id():
    """
    删除用户通知配置
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_notify_by_id():
    """
    获取用户通知配置
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
@operation_service.operation_log_decorator(
    model=NotifyModel,
    operation_type_id=OperationEnum.UPDATE,
    primary_key='notify_id'
)
def update_notify_by_id():
    """
    更新用户通知配置
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
@operation_service.operation_log_decorator(
    model=NotifyModel,
    operation_type_id=OperationEnum.UPDATE,
    primary_key='notify_id'
)
def update_notify_status_by_id():
    """
    更新用户通知配置状态
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def handle_test_notify_by_id():
    """
    测试通知配置
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def handle_notify_by_event_id():
    """
    触发用户的某一类通知操作
    :return:
    """
    pass
