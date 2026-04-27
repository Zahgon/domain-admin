# -*- coding: utf-8 -*-
"""
@File    : uutool_icp_api.py
@Date    : 2024-01-29
@Author  : Peng Shiyu
"""

import requests

from domain_admin.utils.icp_util.icp_item import ICPItem


def get_icp_from_uutool(domain):
    """
    https://uutool.cn/icp/

    {
        "status":1,
        "data":{
            "domain":"baidu.com",
            "is_icp":1,
            "icp_org":"北京百度网讯科技有限公司",
            "icp_no":"京ICP证030173号-1"
        },
        "req_id":"9e0dd2773b3a84244406"
    }

    :param domain:
    :return:


    """
    pass


if __name__ == '__main__':
    print(get_icp_from_uutool('baodu.com').to_dict())
