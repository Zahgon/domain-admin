# -*- coding: utf-8 -*-
"""
@File    : monitor_api.py
@Date    : 2024-01-28
@Author  : Peng Shiyu
"""
import json
from datetime import datetime, timedelta

from flask import request, g
from peewee import SQL, fn
from playhouse.shortcuts import model_to_dict

from domain_admin.enums.monitor_type_enum import MonitorTypeEnum
from domain_admin.enums.operation_enum import OperationEnum
from domain_admin.enums.role_enum import RoleEnum
from domain_admin.enums.time_unit_enum import TimeUnitEnum
from domain_admin.model.log_monitor_model import LogMonitorModel
from domain_admin.model.monitor_model import MonitorModel
from domain_admin.service import monitor_service, file_service, async_task_service, operation_service, auth_service
from domain_admin.service.scheduler_service import scheduler_main
from domain_admin.utils.flask_ext.app_exception import DataNotFoundAppException


@auth_service.permission(role=RoleEnum.USER)
def add_monitor():
    """

    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_monitor_by_id():
    """

    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_monitor_active():
    """
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def remove_monitor_by_id():
    """

    :return:
    """
    pass

@auth_service.permission(role=RoleEnum.USER)
@operation_service.operation_log_decorator(
    model=MonitorModel,
    operation_type_id=OperationEnum.BATCH_DELETE,
    primary_key='monitor_ids'
)
def delete_monitor_by_ids():
    """
    批量删除
    @since v1.6.12
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_monitor_by_id():
    """

    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_monitor_list():
    """

    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def export_monitor_file():
    """
    导出监控文件
    csv格式
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def import_monitor_from_file():
    """
    从文件导入域名
    支持 xlsx 和 csv格式
    :return:
    """
    pass
