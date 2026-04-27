# -*- coding: utf-8 -*-
from __future__ import print_function, unicode_literals, absolute_import, division
import os

from domain_admin.config import TEMP_DIR, TEMP_DIR_BASE_URL, LOG_DIR
from domain_admin.utils import file_util


def resolve_temp_file(filename):
    pass


def resolve_log_file(filename):
    pass


def resolve_temp_url(filename):
    # return urljoin(TEMP_DIR_BASE_URL, filename)
    pass


def get_temp_filename(ext):
    pass


def save_temp_file(update_file):
    """保存上传的文件"""
    pass


if __name__ == '__main__':
    print(get_temp_filename('txt'))
