import os
from src.settings import settings


def write_settings(rbr_settings: dict[str, str]):
    offset = 0
    with open(tmp_path := "new_RichardBurnsRally.ini", "w+") as new_config:
        with open(
            target_path := settings.game_path + "RichardBurnsRally.ini"
        ) as old_config:
            for old_line in old_config:
                offset += 1
                if not (parameter_field := old_line.split("=")):
                    continue
                if (parameter_name := parameter_field[0]) in rbr_settings:
                    new_config.write(
                        f"{parameter_name}={rbr_settings[parameter_name]}\n"
                    )
                    continue
                new_config.write(f"{old_line}")
    os.replace(tmp_path, target_path)
