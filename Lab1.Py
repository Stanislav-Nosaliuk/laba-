mkdir -p lab4 && cd lab4

cat << 'EOF' > main.py
import glob

for f in sorted(glob.glob("fn_*.py")):
    m = __import__(f[:-3])
    getattr(m, "run")()
EOF

cat << 'EOF' > fn_01_math.py
import math
def run(): print(math.sqrt(16))
EOF

cat << 'EOF' > fn_02_random.py
import random
def run(): print(random.randint(1, 10))
EOF

cat << 'EOF' > fn_03_datetime.py
import datetime
def run(): print(datetime.datetime.now().date())
EOF

cat << 'EOF' > fn_04_os.py
import os
def run(): print(os.name)
EOF

cat << 'EOF' > fn_05_json.py
import json
def run(): print(json.dumps({"lab": 4}))
EOF

cat << 'EOF' > fn_06_requests.py
import requests
def run(): print(requests.__name__)
EOF

cat << 'EOF' > fn_07_colorama.py
from colorama import Fore
def run(): print(Fore.GREEN + "OK")
EOF

cat << 'EOF' > fn_08_emoji.py
import emoji
def run(): print(emoji.emojize(":thumbs_up:"))
EOF

cat << 'EOF' > fn_09_pyfiglet.py
import pyfiglet
def run(): print(pyfiglet.figlet_format("L4"))
EOF

cat << 'EOF' > fn_10_rich.py
from rich import print as rprint
def run(): rprint("[bold]Rich OK[/bold]")
EOF

cat << 'EOF' > fn_11_tabulate.py
from tabulate import tabulate
def run(): print(tabulate([["Lab", 4]]))
EOF

cat << 'EOF' > fn_12_faker.py
from faker import Faker
def run(): print(Faker().first_name())
EOF

cat << 'EOF' > fn_13_art.py
from art import tprint
def run(): tprint("OK")
EOF

cat << 'EOF' > fn_14_termcolor.py
from termcolor import colored
def run(): print(colored("Hi", "cyan"))
EOF

cat << 'EOF' > fn_15_validators.py
import validators
def run(): print(validators.domain("github.com"))
EOF

pip install requests colorama emoji pyfiglet rich tabulate faker art termcolor validators
pip freeze > requirements.txt
cd ..
git add lab4 && git commit -m "Add short lab 4" && git push
