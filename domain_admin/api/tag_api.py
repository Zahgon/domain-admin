# -*- coding: utf-8 -*-
"""
@File    : tag_api.py
@Date    : 2023-11-05
"""
from flask import request, g

from domain_admin.enums.role_enum import RoleEnum
from domain_admin.model.tag_model import TagModel
from domain_admin.service import auth_service
from domain_admin.utils.flask_ext.app_exception import DataNotFoundAppException


@auth_service.permission(role=RoleEnum.USER)
def get_tag_by_id():
    """
    添加标签
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def add_tag():
    """
    添加标签
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def update_tag_by_id():
    """
    添加标签
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_all_tag_list():
    """
    获取所有标签，用于筛选器
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def get_tag_list():
    """
    获取所有标签，用于列表显示
    :return:
    """
    pass


@auth_service.permission(role=RoleEnum.USER)
def delete_tag_by_id():
    """
    删除标签
    :return:
    """
    pass
