# -*- coding: utf-8 -*-
"""
@File    : time_unit_enum.py
@Date    : 2024-11-02
@Author  : Peng Shiyu
"""
from __future__ import print_function, unicode_literals, absolute_import, division


class TimeUnitEnum(object):
    """
    时间单位枚举值
    @since v1.6.56
    """
    # 毫秒
    Millisecond = 1

    # 秒
    Second = 2

    # 分钟
    Minute = 3

    # 小时
    Hour = 4

    # 天
    Day = 5

    # 周
    Week = 6

    # 月
    Month = 7

    # 年
    Year = 8

    @staticmethod
    def get_config():
        pass

    @staticmethod
    def get_label(value):
        pass

    @staticmethod
    def get_value(label):
        pass

    @staticmethod
    def to_millisecond(value, unit=Second):
        # 基础单位：毫秒
        pass
