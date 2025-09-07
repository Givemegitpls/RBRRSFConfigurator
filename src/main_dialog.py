from .monitors.dialog import dialog as monitor_dialog
from .auth.dialog import dialog as auth_dialog


def dialog():
    match input("1)Setup resolution\n2)Setup auth\n"):
        case "1":
            monitor_dialog()
        case "2":
            auth_dialog()
        case _:
            return
