# -*- coding: utf-8 -*-
"""
group_service.py
"""
from __future__ import print_function, unicode_literals, absolute_import, division
from __future__ import print_function, unicode_literals, absolute_import, division

from peewee import chunked

from domain_admin.model.group_model import GroupModel
from domain_admin.utils.flask_ext.app_exception import ForbiddenAppException


def check_group_permission(group_id, user_id):
    """
    权限检查
    :param group_id:
    :param user_id:
    :return:
    """
    pass


def get_or_create_group_map(lst, user_id):
    """
    获取分组名和分组id映射关系，如果不存在则导入
    :param lst: List[str] 分组列表
    :param user_id: int 用户id
    :return:
    """
    pass


def get_group_map(lst, user_id):
    """
    获取分组映射
    :param lst:  List[str]
    :param user_id: int
    :return:
    """
    pass


def load_group_name(lst):
    """
    加载分类名
    :param lst:
    :return: list with group_name
    """
    pass


def get_group_name_by_id(group_id):
    """
    获取分组名称
    :param group_id:
    :return:
    """
    pass
