from src.settings import settings
import os


def change_profile(autologin: str, login: str, password: str):
    login_params = ["auto", "name", "pass"]
    with open(tmp_path := "new_RallySimFans.ini", "w+") as new_config:
        with open(target_path := settings.game_path + "RallySimFans.ini") as old_config:
            current_part = ""
            for old_line in old_config:
                if old_line[0] == "[":
                    current_part = ""
                    for c in old_line[1:]:
                        if c == "]":
                            break
                        current_part += c
                if (current_part == "login") and (
                    old_line.split(" = ")[0] in login_params
                ):
                    continue
                new_config.write(f"{old_line}")
                if "[login]" in old_line:
                    new_config.write(
                        f"auto = {autologin}\nname = {login}\npass = {password}\n"
                    )
    os.replace(tmp_path, target_path)
