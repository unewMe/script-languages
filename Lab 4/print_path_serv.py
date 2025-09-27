from helpers.env_vars import EnvVarsServ
from pprint import pprint

env_vars = EnvVarsServ()
def print_path_serv_w_files():
    pprint(env_vars.get_path_dirs_w_files())

def print_path_serv():
    pprint(env_vars.get_path_dirs())

if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "-e",
        "--exec",
        action="store_true",
        help="Print direct with execs",
    )

    if parser.parse_args().exec:
        print_path_serv_w_files()
    else:
        print_path_serv()
