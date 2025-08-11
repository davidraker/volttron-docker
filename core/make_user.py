import json
import os

from pathlib import Path
from passlib.hash import argon2


def create_web_map(username, password, groups=None, return_json=False):
    groups = groups if isinstance(groups, list) else [groups] if groups else ['admin', 'vui']
    web_users_dict = {
        username: {
            "hashed_password": argon2.hash(password),
            "groups": groups
        }
    }
    return web_users_dict if not return_json else json.dumps(web_users_dict)

def save_web_users_json_file(username, password, groups=None):
    volttron_home = Path(os.getenv('VOLTTRON_HOME', f'{os.getenv("HOME")}/.volttron'))
    with open(volttron_home/'web_users.json', 'w') as f:
        json.dump(create_web_map(username, password, groups), f)
