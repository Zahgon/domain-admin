# -*- coding: utf-8 -*-
"""
@File    : csv_util.py
@Date    : 2023-10-14
"""
import io
import csv


def read_csv(filename):
    """
    读取csv文件 适合完整导入
    :param filename: str
    :return: iterator
    """
    pass


def write_csv(filename, rows):
    """
    读取csv文件 适合完整导入
    :param rows: list
    :param filename: str
    :return:
    """
    pass


if __name__ == '__main__':
    # write_csv('./demo.csv', [
    #     {'name': 'Tom', 'age': 23},
    #     {'name': 'Jack', 'age': 24},
    # ])

    for row in read_csv('./demo.csv'):
        print(row)
