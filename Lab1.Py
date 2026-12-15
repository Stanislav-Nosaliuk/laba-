mkdir -p lab4 && cd lab4

cat << 'EOF' > main.py
from fn_math import run_math
from fn_random import run_random
from fn_datetime import run_datetime
from fn_os import run_os
from fn_json import run_json
from fn_requests import run_requests
from fn_colorama import run_colorama
from fn_emoji import run_emoji
from fn_pyfiglet import run_pyfiglet
from fn_rich import run_rich
from fn_tabulate import run_tabulate
from fn_faker import run_faker
from fn_art import run_art
from fn_termcolor import run_termcolor
from fn_validators import run_validators


def main():
    choice = input("Введіть номер функції (1-15) або 'all' для запуску всіх: ")
    actions = {
        "1": run_math,
        "2": run_random,
        "3": run_datetime,
        "4": run_os,
        "5": run_json,
        "6": run_requests,
        "7": run_colorama,
        "8": run_emoji,
        "9": run_pyfiglet,
        "10": run_rich,
        "11": run_tabulate,
        "12": run_faker,
        "13": run_art,
        "14": run_termcolor,
        "15": run_validators,
    }
    if choice == "all":
        for func in actions.values():
            func()
    elif choice in actions:
        actions[choice]()
    else:
        print("Невірний вибір")


if __name__ == "__main__":
    main()
EOF

cat << 'EOF' > fn_math.py
import math


def run_math():
    num = float(input("Введіть число для квадратного кореня: "))
    print("Корінь:", math.sqrt(num))
EOF

cat << 'EOF' > fn_random.py
import random


def run_random():
    a = int(input("Від: "))
    b = int(input("До: "))
    print("Випадкове число:", random.randint(a, b))
EOF

cat << 'EOF' > fn_datetime.py
import datetime


def run_datetime():
    now = datetime.datetime.now()
    print("Поточний час:", now.strftime("%Y-%m-%d %H:%M:%S"))
EOF

cat << 'EOF' > fn_os.py
import os


def run_os():
    print("Поточна директорія:", os.getcwd())
EOF

cat << 'EOF' > fn_json.py
import json


def run_json():
    name = input("Введіть ім'я: ")
    data = {"student": name, "lab": 4}
    print("JSON:", json.dumps(data, ensure_ascii=False))
EOF

cat << 'EOF' > fn_requests.py
import requests


def run_requests():
    print("Версія requests:", requests.__version__)
EOF

cat << 'EOF' > fn_colorama.py
from colorama import Fore, init


def run_colorama():
    init(autoreset=True)
    text = input("Введіть текст: ")
    print(Fore.GREEN + text)
EOF

cat << 'EOF' > fn_emoji.py
import emoji


def run_emoji():
    print(emoji.emojize("Готово :check_mark_button:"))
EOF

cat << 'EOF' > fn_pyfiglet.py
import pyfiglet


def run_pyfiglet():
    word = input("Введіть коротке слово: ")
    print(pyfiglet.figlet_format(word))
EOF

cat << 'EOF' > fn_rich.py
from rich.console import Console


def run_rich():
    console = Console()
    console.print("[bold cyan]Вивід через бібліотеку rich[/bold cyan]")
EOF

cat << 'EOF' > fn_tabulate.py
from tabulate import tabulate


def run_tabulate():
    rows = [["Лаба 4", "16 файлів"], ["Фріз", "requirements.txt"]]
    print(tabulate(rows, headers=["Пункт", "Значення"]))
EOF

cat << 'EOF' > fn_faker.py
from faker import Faker


def run_faker():
    fake = Faker()
    print("Випадкове ім'я:", fake.name())
EOF

cat << 'EOF' > fn_art.py
from art import text2art


def run_art():
    print(text2art("LAB4"))
EOF

cat << 'EOF' > fn_termcolor.py
from termcolor import colored


def run_termcolor():
    msg = input("Введіть повідомлення: ")
    print(colored(msg, "yellow"))
EOF

cat << 'EOF' > fn_validators.py
import validators


def run_validators():
    url = input("Введіть URL: ")
    print("URL коректний:", validators.url(url))
EOF

pip install requests colorama emoji pyfiglet rich tabulate faker art termcolor validators
pip freeze > requirements.txt
cd ..
git add lab4 && git commit -m "Add lab 4" && git push
