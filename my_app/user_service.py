from dataclasses import dataclass
from enum import Enum, auto
from typing import Protocol, Annotated

from anydi import singleton, Module, provider
from anydi.ext.django import container


# --- Basic example
@singleton
class UserRepository:
    def create(self) -> None:
        print("Create User  in UserRepository.")
        print("User created in UserRepository.")


@singleton
@dataclass
class UserService:
    repository: UserRepository

    def create_user(self):
        print("Create User  in UserService.")
        self.repository.create()
        print("User created in UserService.")


# --- Advanced
class UserRole(Enum):
    ADMINISTRATOR = auto()
    GENERAL = auto()


class IUserService(Protocol):
    def create_user(self) -> None: ...


@dataclass
class UserServiceByAdministrator(IUserService):
    repository: UserRepository

    def create_user(self) -> None:
        print("Create User  by Administrator.")
        self.repository.create()
        print("User created by Administrator.")


@dataclass
class UserServiceByGeneralUser(IUserService):
    repository: UserRepository
    def create_user(self) -> None:
        print("Create User  by General User.")
        self.repository.create()
        print("User created by General User.")


class UserServiceModule(Module):
    @provider(scope="singleton")
    def by_administrator(self, repository: UserRepository) -> Annotated[IUserService, UserRole.ADMINISTRATOR]:
        return UserServiceByAdministrator(repository)

    @provider(scope="singleton")
    def by_general_user(self, repository: UserRepository) -> Annotated[IUserService, UserRole.GENERAL]:
        return UserServiceByGeneralUser(repository)


container.register_module(UserServiceModule)

# Check if registered in container
assert container.is_registered(Annotated[IUserService, UserRole.ADMINISTRATOR])
assert container.is_registered(Annotated[IUserService, UserRole.GENERAL])
