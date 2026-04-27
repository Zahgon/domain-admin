# -*- coding: utf-8 -*-
"""
@File    : log_monitor_api.py
@Date    : 2024-01-28
@Author  : Peng Shiyu
"""
from flask import g, request
from playhouse.shortcuts import model_to_dict

from domain_admin.enums.role_enum import RoleEnum
from domain_admin.model.log_monitor_model import LogMonitorModel
from domain_admin.service import auth_service


@auth_service.permission(role=RoleEnum.USER)
def get_log_monitor_list():
    """
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def clear_log_monitor():
    """
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def clear_all_log_monitor():
    """
    :return:
    """
    pass
