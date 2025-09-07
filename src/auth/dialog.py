from .auth import change_profile
from src.settings import settings


def dialog():
    login = input("Input login\n")
    password = input("Input password\n")
    change_profile(settings.default_autologin_state, login, password)
