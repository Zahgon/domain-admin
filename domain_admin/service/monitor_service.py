# -*- coding: utf-8 -*-
"""
@File    : monitor_service.py
@Date    : 2024-01-28
@Author  : Peng Shiyu
"""
import json
from datetime import datetime, timedelta
from functools import wraps

import requests
import six
from peewee import fn, chunked

from domain_admin.config import USER_AGENT
from domain_admin.enums.monitor_status_enum import MonitorStatusEnum
from domain_admin.enums.monitor_type_enum import MonitorTypeEnum
from domain_admin.enums.time_unit_enum import TimeUnitEnum
from domain_admin.log import logger
from domain_admin.model import monitor_model
from domain_admin.model.base_model import db
from domain_admin.model.log_monitor_model import LogMonitorModel
from domain_admin.model.monitor_model import MonitorModel
from domain_admin.service import notify_service, file_service, async_task_service
from domain_admin.service.scheduler_service import scheduler_main
from domain_admin.utils import datetime_util, file_util


def monitor_log_decorator(func):
    """
    监控任务的日志装饰器
    """
    pass


def monitor_notify_decorator(func):
    """
    监控任务的日志装饰器
    """
    pass


def handle_monitor_exception_restore(monitor_row):
    # 如果上一次记录是失败的，则需要触发监测异常恢复通知
    pass


def handle_monitor_exception(monitor_row, error):
    # 检查连续失败次数是否大于最大允许失败次数，增加容错
    pass


def run_monitor_warp(monitor_row):
    pass


@monitor_log_decorator
@monitor_notify_decorator
def run_monitor(monitor_row):
    """
    :param monitor_row:
    :return:
    """
    pass


def run_http_monitor(url, method='GET', timeout=3):
    pass


@db.connection_context()
def run_monitor_task():
    pass


def load_monitor_log_count(lst):
    pass


def get_monitor_list_query(**params):
    pass


def export_monitor_to_file(rows, ext):
    """
    导出域名到文件
    :param rows:
    :return:
    """
    pass


def import_monitor_from_file(filename, user_id):
    pass


def is_between_allow_error_count(monitor_row):
    """
    连续失败次数是否在允许范围内
    :param monitor_row:
    :return:

    注意：先触发的事件，才写入日志
    """
    pass


@async_task_service.async_task_decorator("更新监控信息")
def run_init_monitor_task_async(user_id):
    pass
