from helpers.env_vars import EnvVarsServ
from pprint import pprint
import sys


def print_env_vars():
    env_vars = EnvVarsServ()
    pprint(env_vars.get_env_vars(*(sys.argv[1:])))


if __name__ == '__main__':
    print_env_vars()
