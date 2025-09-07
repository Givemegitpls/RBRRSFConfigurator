import os


def get_resolutions() -> dict["str", list["str"]]:
    prepath = "/sys/class/drm"
    resolutions: dict["str", list["str"]] = {}
    for path in os.listdir(prepath):
        if not os.path.exists(modes_path := f"{prepath}/{path}/modes"):
            continue
        with open(modes_path) as f:
            modes = f.read().split("\n")
            modes.remove("")
            if modes:
                resolutions[path] = modes
    return resolutions
