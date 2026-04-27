# -*- coding: utf-8 -*-
from __future__ import print_function, unicode_literals, absolute_import, division
import math
from datetime import datetime

from peewee import DateTimeField, BooleanField, TextField, AutoField

from domain_admin.model.base_model import BaseModel
from domain_admin.utils import datetime_util


class LogSchedulerModel(BaseModel):
    """日志"""
    id = AutoField(primary_key=True)

    # 状态
    status = BooleanField(default=False)

    # 执行结果
    error_message = TextField(default='')

    # 创建时间
    create_time = DateTimeField(default=datetime.now)

    # 更新时间
    update_time = DateTimeField(default=None, null=True)

    class Meta:
        table_name = 'log_scheduler'

    @property
    def total_time(self):
        pass

    @property
    def total_time_label(self):
        pass
