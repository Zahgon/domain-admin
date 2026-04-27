# -*- coding: utf-8 -*-
"""
@File    : scheduler_main.py
@Date    : 2024-01-28
@Author  : Peng Shiyu
"""

from __future__ import print_function, unicode_literals, absolute_import, division

import traceback
from datetime import datetime

from apscheduler.schedulers.background import BackgroundScheduler
from domain_admin.service.scheduler_service import scheduler_config

from domain_admin.enums.config_key_enum import ConfigKeyEnum
from domain_admin.log import logger
from domain_admin.model.base_model import db
from domain_admin.model.log_scheduler_model import LogSchedulerModel
from domain_admin.service import system_service, monitor_service
from domain_admin.service.scheduler_service import scheduler_log, scheduler_util
from domain_admin.utils import datetime_util

scheduler = BackgroundScheduler(job_defaults=scheduler_config.JOB_DEFAULTS)


def init_scheduler():
    pass


def update_job(cron_exp):
    # scheduler.remove_all_jobs()

    # cron 定时任务
    # Bugfix: 用户输入的cron表达式有多余的空格
    pass


def run_one_monitor_task(monitor_row):
    pass


def update_monitor_task(next_run_time):
    pass


def get_monitor_task_next_run_time():
    pass


def run_monitor_task():
    pass


# fix: OperationalError: (2006, ‘MySQL server has gone away’)
# see: http://docs.peewee-orm.com/en/latest/peewee/database.html#context-managers
@db.connection_context()
def run_task():
    """
    定时任务
    :return:
    """
    pass
