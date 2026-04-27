# -*- coding: utf-8 -*-
"""
@File    : scheduler_util.py
@Date    : 2024-01-28
@Author  : Peng Shiyu
"""


def crontab_compatible_weekday(expr):
    """
    :param expr:
    :return:

    bugfix: 0-6表示周一到周日，改为周日到周六，并支持7为周日
    day_of_week: number or name of weekday (0-6 or mon,tue,wed,thu,fri,sat,sun)
    ref: https://github.com/agronholm/apscheduler/issues/286#issuecomment-449273964
    """
    pass
