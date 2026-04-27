# -*- coding: utf-8 -*-
"""
@File    : scheduler_log.py
@Date    : 2024-01-28
@Author  : Peng Shiyu
"""

from __future__ import print_function, unicode_literals, absolute_import, division

import logging
import warnings
from logging.handlers import RotatingFileHandler

from domain_admin.config import APP_MODE
from domain_admin.service.file_service import resolve_log_file

warnings.filterwarnings(action="ignore")


def init_log():
    pass
