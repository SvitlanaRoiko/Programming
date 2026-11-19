from work_requests import get_website_status
from work_rich import show_colored_text
from work_pillow import create_image
from work_qrcode import make_qr
from work_numpy import numpy_sum
from work_colorama import colored_output
from work_emoji import smile
from work_figlet import big_text
from work_faker import fake_person
from work_tqdm import progress_bar

from work_math import show_sqrt
from work_random import random_number
from work_datetime import show_today
from work_os import show_current_folder
from work_json import json_example


def main():
    print(get_website_status("https://www.google.com"))
    show_colored_text()
    print(create_image())
    print(make_qr("https://www.google.com"))
    print(numpy_sum())
    print(colored_output())
    print(smile())
    print(big_text("LAB 4"))
    print(fake_person())
    print(progress_bar())

    print(show_sqrt(16))
    print(random_number())
    print(show_today())
    print(show_current_folder())
    print(json_example())


if __name__ == "__main__":
    main()
