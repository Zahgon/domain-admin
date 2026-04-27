# -*- coding: utf-8 -*-
"""
异步任务
async_task_service.py
"""

from __future__ import print_function, unicode_literals, absolute_import, division

import json
import traceback
from concurrent.futures.thread import ThreadPoolExecutor
from functools import wraps

import six
from flask import g

from domain_admin.log import logger
from domain_admin.model.base_model import db
from domain_admin.model.log_async_task_model import AsyncTaskModel
from domain_admin.utils import datetime_util, json_util

executor = ThreadPoolExecutor()


def submit_task(fn, *args, **kwargs):
    """
    执行异步任务
    see:
    https://pengshiyu.blog.csdn.net/article/details/114700730
    :param fn:
    :param args:
    :param kwargs:
    :return:
    """
    return executor.submit(fn, *args, **kwargs)


def async_task_decorator(task_name):
    """
    执行异步任务的装饰器
    :param task_name:
    :return:
    """

    def outer_wrapper(func):
        @wraps(func)
        pass

    return outer_wrapper


def sync_task_decorator(task_name):
    """
    同步任务的日志装饰器
    :param task_name:
    :return:
    """

    def outer_wrapper(func):
        @wraps(func)
        pass

    return outer_wrapper
