import ssl
from ftplib import FTP_TLS
import OpenSSL
from domain_admin.enums.ssl_type_enum import SSLTypeEnum
from domain_admin.utils import domain_util, time_util, json_util
from domain_admin.utils.cert_util import cert_common

# 默认的ftp端口
DEFAULT_FTP_PORT = 21

# www.
WWW_WITH_DOT = 'www.'

def verify_cert(cert, domain):
    """
    验证证书和域名是否匹配
    :param cert:
    :param domain:
    :return:
    """
    pass


def get_ftp_cert(
        domain,
        host=None,
        port=DEFAULT_FTP_PORT,
        timeout=3,
        #ssl_type=SSLTypeEnum.SSL_TLS
):
    """
    不验证证书，仅验证域名
    支持通配符
    :param ssl_type:
    :param domain: str
    :param host: str
    :param port: int
    :param timeout: int
    :return:
    """
    pass


def get_ftp_cert_by_ftplib(
        domain,
        host=None,
        port=DEFAULT_FTP_PORT,
        timeout=3,
        #ssl_type=SSLTypeEnum.SSL_TLS
):
    """
    不验证证书，仅验证域名
    支持通配符
    :param ssl_type:
    :param domain: str
    :param host: str
    :param port: int
    :param timeout: int
    :return:
    """
    pass
