# -*- coding: utf-8 -*-
from __future__ import print_function, unicode_literals, absolute_import, division

import traceback

from flask import request, make_response, send_file
from flask_cors import CORS
from werkzeug.middleware.proxy_fix import ProxyFix

from domain_admin import compat
from domain_admin.log import logger
from domain_admin.config import TEMP_DIR, APP_MODE
from domain_admin.model.base_model import db
from domain_admin.model.database import init_database
from domain_admin.router import api_map, permission
from domain_admin.service import scheduler_service, system_service
from domain_admin.service import version_service
from domain_admin.utils.flask_ext import handler
from domain_admin.utils.flask_ext import register
from domain_admin.utils.flask_ext.flask_app import FlaskApp
from domain_admin.utils.whois_util import whois_util

app = FlaskApp(
    import_name=__name__,
    static_folder="public",
    static_url_path="/"
)


@app.before_request
def before_request():
    """跨域请求会出现options，直接返回即可"""
    pass


@app.teardown_request
def teardown_request(exc):
    pass


@app.get('/')
def index():
    """
    静态首页
    :return:
    """
    pass


@app.get('/m/')
def mobile():
    """
    移动端首页
    :return:
    """
    pass


@app.get('/test')
def app_hello():
    """
    测试页
    :return:
    """
    pass


@app.get('/temp/<path:filename>')
def temp(filename):
    """临时文件"""
    pass


def init_app(flask_app):
    """
    初始化app
    :param flask_app:
    :return:
    """
    pass

    # 尝试更新whois_servers文件
    # try:
    #     whois_util.update_whois_servers()
    # except Exception as e:
    #     if APP_MODE == 'development':
    #         logger.error(traceback.format_exc())


init_app(app)
