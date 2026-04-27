# -*- coding: utf-8 -*-
"""
@File    : account_storage.py
@Date    : 2024-08-01
code from certbot
"""
import functools
import os
import shutil
from abc import abstractmethod, ABCMeta
from typing import List, Optional, Dict

import josepy as jose
from acme.client import ClientV2
from acme import fields as acme_fields, messages
from domain_admin.log import logger
from domain_admin.utils.acme_util.account import errors
from domain_admin.utils.acme_util.account.account import Account


class AccountStorage(metaclass=ABCMeta):
    """Accounts storage interface."""

    @abstractmethod
    def find_all(self) -> List['Account']:  # pragma: no cover
        """Find all accounts.

        :returns: All found accounts.
        :rtype: list

        """
        pass

    @abstractmethod
    def load(self, account_id: str) -> 'Account':  # pragma: no cover
        """Load an account by its id.

        :raises .AccountNotFound: if account could not be found
        :raises .AccountStorageError: if account could not be loaded

        :returns: The account loaded
        :rtype: .Account

        """
        pass

    @abstractmethod
    def save(self, account: 'Account', client: ClientV2) -> None:  # pragma: no cover
        """Save account.

        :raises .AccountStorageError: if account could not be saved

        """
        pass


class AccountMemoryStorage(AccountStorage):
    """In-memory account storage."""

    def __init__(self, initial_accounts: Optional[Dict[str, Account]] = None) -> None:
        self.accounts = initial_accounts if initial_accounts is not None else {}

    def find_all(self) -> List[Account]:
        pass

    def save(self, account: Account, client: ClientV2) -> None:
        pass

    def load(self, account_id: str) -> Account:
        pass


class AccountFileStorage(AccountStorage):
    """Accounts file storage.

    :ivar certbot.configuration.NamespaceConfig config: Client configuration

    """

    def __init__(self, config) -> None:
        self.config = config
        os.makedirs(config.accounts_dir)

    def _account_dir_path(self, account_id: str) -> str:
        pass

    def _account_dir_path_for_server_path(self, account_id: str, server_path: str) -> str:
        pass

    @classmethod
    def _regr_path(cls, account_dir_path: str) -> str:
        pass

    @classmethod
    def _key_path(cls, account_dir_path: str) -> str:
        pass

    @classmethod
    def _metadata_path(cls, account_dir_path: str) -> str:
        pass

    def _find_all_for_server_path(self, server_path: str) -> List[Account]:
        pass

    def find_all(self) -> List[Account]:
        pass

    def _symlink_to_account_dir(self, prev_server_path: str, server_path: str,
                                account_id: str) -> None:
        pass

    def _symlink_to_accounts_dir(self, prev_server_path: str, server_path: str) -> None:
        pass

    def _load_for_server_path(self, account_id: str, server_path: str) -> Account:
        pass

    def load(self, account_id: str) -> Account:
        pass

    def save(self, account: Account, client: ClientV2) -> None:
        """Create a new account.

        :param Account account: account to create
        :param ClientV2 client: ACME client associated to the account

        """
        pass

    def update_regr(self, account: Account) -> None:
        """Update the registration resource.

        :param Account account: account to update

        """
        pass

    def update_meta(self, account: Account) -> None:
        """Update the meta resource.

        :param Account account: account to update

        """
        pass

    def delete(self, account_id: str) -> None:
        """Delete registration info from disk

        :param account_id: id of account which should be deleted

        """
        pass

    def _delete_account_dir_for_server_path(self, account_id: str, server_path: str) -> None:
        pass

    def _delete_accounts_dir_for_server_path(self, server_path: str) -> None:
        pass

    def _delete_links_and_find_target_dir(self, server_path: str,
                                          link_func: Callable[[str], str]) -> str:
        """Delete symlinks and return the nonsymlinked directory path.

        :param str server_path: file path based on server
        :param callable link_func: callable that returns possible links
            given a server_path

        :returns: the final, non-symlinked target
        :rtype: str

        """
        pass

    def _prepare(self, account: Account) -> str:
        pass

    def _create(self, account: Account, dir_path: str) -> None:
        pass

    def _update_regr(self, account: Account, dir_path: str) -> None:
        pass

    def _update_meta(self, account: Account, dir_path: str) -> None:
        pass
