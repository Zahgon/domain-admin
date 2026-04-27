# -*- coding: utf-8 -*-
from __future__ import print_function, unicode_literals, absolute_import, division

from datetime import datetime, timedelta

from flask import request, g

from domain_admin import version
from domain_admin import config
from domain_admin.enums.config_key_enum import ConfigKeyEnum
from domain_admin.enums.monitor_status_enum import MonitorStatusEnum
from domain_admin.enums.role_enum import RoleEnum
from domain_admin.model.domain_info_model import DomainInfoModel
from domain_admin.model.domain_model import DomainModel
from domain_admin.model.monitor_model import MonitorModel
from domain_admin.model.system_model import SystemModel
from domain_admin.service import scheduler_service, auth_service
from domain_admin.service.scheduler_service import scheduler_main
from domain_admin.utils import datetime_util, email_util


@auth_service.permission(role=RoleEnum.ADMIN)
def update_system_config():
    """
    更新单个配置
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.ADMIN)
def get_all_system_config():
    """
    获取所有配置项
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.ADMIN)
def get_system_env_config():
    """
    获取配置项
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.ADMIN)
def get_cron_config():
    """
    获取配置项
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.ADMIN)
def update_cron_config():
    """
    更新cron配置
    :return:
    """
    pass


def get_system_version():
    """
    获取当前应用版本号
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_system_data():
    pass


@auth_service.permission(role=RoleEnum.ADMIN)
def get_monitor_task_next_run_time():
    pass


@auth_service.permission(role=RoleEnum.ADMIN)
def send_test_email():
    """
    发送测试邮件
    :return:
    """
    pass
