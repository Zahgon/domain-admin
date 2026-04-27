# -*- coding: utf-8 -*-
"""
@File    : certificate_service.py
@Date    : 2024-03-31
"""
import requests
from peewee import fn

from domain_admin.enums.deploy_status_enum import DeployStatusEnum
from domain_admin.enums.object_enum import ObjectEnum
from domain_admin.model.certificate_model import CertificateModel
from domain_admin.model.deploy_cert_model import DeployCertModel
from domain_admin.model.deploy_webhook_model import DeployWebhookModel
from domain_admin.utils import datetime_util
from domain_admin.utils.flask_ext.app_exception import DataNotFoundAppException


def load_cert_deploy_count(lst):
    pass


def get_certificate_row(certificate_id, user_id):
    # check data
    pass


def deploy_certificate_by_webhook(
        certificate_row: CertificateModel,
        deploy_webhook_row: DeployWebhookModel
):
    """
    @since v1.6.52
    """
    pass


def load_api_deploy_status(lst):
    pass
