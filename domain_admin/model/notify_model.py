# -*- coding: utf-8 -*-
from __future__ import print_function, unicode_literals, absolute_import, division
import json
from datetime import datetime

from peewee import IntegerField, DateTimeField, TextField, AutoField, BooleanField

from domain_admin.config import DEFAULT_BEFORE_EXPIRE_DAYS
from domain_admin.enums.event_enum import EventEnum
from domain_admin.enums.notify_type_enum import NotifyTypeEnum
from domain_admin.model.base_model import BaseModel


class NotifyModel(BaseModel):
    """通知配置"""
    id = AutoField(primary_key=True)

    # 用户id
    user_id = IntegerField(null=False)

    # 事件分类
    event_id = IntegerField(null=False, default=EventEnum.SSL_CERT_EXPIRE)

    # 通知方式
    type_id = IntegerField(null=False, default=NotifyTypeEnum.Unknown)

    # 过期剩余天数
    expire_days = IntegerField(null=False, default=DEFAULT_BEFORE_EXPIRE_DAYS)

    # 分组
    groups_raw = TextField(default=None, null=True)

    # 原始值
    value_raw = TextField(default=None, null=True)

    # 启用状态
    status = BooleanField(null=False, default=True)

    # 备注说明
    comment = TextField(default='', null=False)

    # 创建时间
    create_time = DateTimeField(default=datetime.now)

    # 更新时间
    update_time = DateTimeField(default=datetime.now)

    class Meta:
        table_name = 'tb_notify'

        # 移除唯一索引
        # indexes = (
        #     # 唯一索引
        #     (('user_id', 'type_id'), True),
        # )

    @property
    def value(self):
        pass

    @property
    def groups(self):
        pass

    # email参数
    @property
    def email_list(self):
        pass

    # webhook参数
    @property
    def webhook_method(self):
        pass

    @property
    def webhook_url(self):
        pass

    @property
    def webhook_headers(self):
        pass

    @property
    def webhook_body(self):
        pass

    # 企业微信参数
    @property
    def work_weixin_corpid(self):
        pass

    @property
    def work_weixin_corpsecret(self):
        pass

    @property
    def work_weixin_body(self):
        pass

    # dingtalk
    @property
    def ding_talk_appkey(self):
        pass

    @property
    def ding_talk_appsecret(self):
        pass

    @property
    def ding_talk_body(self):
        pass

    # 飞书
    @property
    def feishu_body(self):
        pass

    @property
    def feishu_params(self):
        pass

    @property
    def feishu_app_id(self):
        pass

    @property
    def feishu_app_secret(self):
        pass

    # telegram
    @property
    def telegram_token(self):
        pass

    @property
    def telegram_chat_id(self):
        pass

    @property
    def telegram_proxies(self):
        pass

    @property
    def telegram_body(self):
        pass
