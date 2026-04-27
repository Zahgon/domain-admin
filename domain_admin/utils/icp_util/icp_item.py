# -*- coding: utf-8 -*-
"""
@File    : icp_item.py
@Date    : 2024-01-29
@Author  : Peng Shiyu
"""
import json


class ICPItem(object):
    """
    统一的返回格式
    """
    domain = ''
    # 主办单位名称
    name = ''
    # ICP备案/许可证号
    icp = ''

    def to_dict(self):
        pass

    def __str__(self):
        return '<ICPItem>: ' + json.dumps(self.to_dict(), ensure_ascii=False)
