# -*- coding: utf-8 -*-
"""
@File    : util.py
@Date    : 2023-03-25
"""
from __future__ import print_function, unicode_literals, absolute_import, division

import io
import os
import socket
from os import path

import requests

from domain_admin.utils.whois_util.config import TEMP_WHOIS_SERVERS_PATH, DEFAULT_WHOIS_SERVERS_PATH


def parse_whois_raw(whois_raw):
    """
    解析键值对
    :param whois_raw: str
    :return:
    """
    pass


def get_whois_raw(domain, server, port=43, timeout=5):
    """
    发送http请求，获取信息
    :param domain: str
    :param server: str
    :param port: int
    :param timeout: int
    :return: str
    """
    pass


def load_whois_servers():
    """
    加载域名查询服务器配置
    :return: dict {
        root: server
        ...
    }
    """
    pass

