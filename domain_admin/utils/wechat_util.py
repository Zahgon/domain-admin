"""
@File    : wechat_util.py
@Date    : 2025-06-04
"""
import requests

from domain_admin.log import logger


def validate_url_for_wechat(url):
    """
    调用腾讯安全接口检查URL
    return
        eg: {'data': '没有拦截该网址', 'reCode': -202}
    """
    pass


if __name__ == '__main__':
    validate_url_for_wechat('https://github.com')
