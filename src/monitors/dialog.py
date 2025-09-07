from .resolution import get_resolutions
from .edit_settings import write_settings


def get_list_of_unique(items: list[str]):
    unique_items: list[str] = []
    for item in items:
        if item not in unique_items:
            unique_items.append(item)
    return unique_items


def resolution_dialog(choosed_monitor_resolutions: list[str]) -> None:
    print("choose resolution")
    for i, option in enumerate(choosed_monitor_resolutions):
        print(f"{i + 1}){option}")
    choosed_resolution_option = input()
    if choosed_resolution_option not in [
        str(i) for i in range(1, len(choosed_monitor_resolutions) + 1)
    ]:
        return
    choosed_resolution_str = choosed_monitor_resolutions[
        int(choosed_resolution_option) - 1
    ]
    print(choosed_resolution_str)
    choosed_resolution = choosed_resolution_str.split("x")
    write_settings({"XRes": choosed_resolution[0], "YRes": choosed_resolution[1]})


def monitors_dialog() -> None:
    monitors_specs = get_resolutions()
    monitors = list(monitors_specs.keys())
    if not monitors:
        print("wtf?")
        return
    elif len(monitors) == 1:
        monitor_unique_resolutions = get_list_of_unique(monitors_specs[monitors[0]])
        resolution_dialog(monitor_unique_resolutions)
        return
    print("choose monitor")
    for i, option in enumerate(monitors):
        print(f"{i + 1}){option}")
    choosed_monitor_option = input()
    if choosed_monitor_option in [str(i) for i in range(1, len(monitors) + 1)]:
        choosed_monitor_name = monitors[int(choosed_monitor_option) - 1]
        monitor_unique_resolutions = get_list_of_unique(
            monitors_specs[choosed_monitor_name]
        )
        resolution_dialog(monitor_unique_resolutions)


def fullscreen_dialog():
    user_answer = input(
        "What do you want to do with fullscreen?\n1)Enable\n2)Disable\n"
    )
    match user_answer:
        case "1":
            write_settings({"Fullscreen": "true"})
        case "2":
            write_settings({"Fullscreen": "false"})
        case _:
            pass


def main_dialog():
    target_page = input("Choose options:\n1)Set resolution\n2)Toggle fullscreen\n")
    match target_page:
        case "1":
            monitors_dialog()
        case "2":
            fullscreen_dialog()
        case _:
            pass
