import sys

from ssh_reader import ssh_reader
from ssh_analyzer import SSHAnalyzer

import argparse
from logging_info import configure_logging


def get_args():
    parser = argparse.ArgumentParser(description='SSH Log Analyzer')
    parser.add_argument('log_file', type=str, help='The path to the log file')
    parser.add_argument('--log_level', type=str, default='DEBUG',
                        choices=['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'],
                        help='Minimal logging level (default: DEBUG)')

    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    subparsers.add_parser('ipv4s', help='Display all IPv4 addresses found in the log file')
    subparsers.add_parser('users', help='Display all users found in the log file')
    subparsers.add_parser('messages_types', help='Display list of message types found in the log file')

    stats_parser = subparsers.add_parser('stats', help='Display statistics for the log file')
    stats_parser.add_argument('--random_logs', type=int, help='Display given number of random logs for a random user')
    stats_parser.add_argument('--global_duration', action='store_true', help='Display global duration statistics')
    stats_parser.add_argument('--users_duration', action='store_true', help='Display duration statistics for each user')
    stats_parser.add_argument('--most_least_common_users', action='store_true',
                              help='Display most and least common users')

    brute_force_parser = subparsers.add_parser('brute_force', help='Detect brute-force attacks')
    brute_force_parser.add_argument('max_interval', type=int, help='Max interval between login attempts in seconds')
    brute_force_parser.add_argument('min_attempts', type=int, help='Min number of login attempts')
    brute_force_parser.add_argument('--globally', action='store_true',
                                    help='Display for single user brute-force attacks')

    return parser.parse_args()


def main():
    args = get_args()
    configure_logging(args.log_level)
    ssh_logs = ssh_reader(args.log_file)
    if args.command == 'ipv4s':
        for log in ssh_logs:
            print(f" Log: {log} \t IPv4: {log.get_ipv4s_from_log}")

    elif args.command == 'users':
        for log in ssh_logs:
            print(f" Log: {log} \t User: {log.user}")


    elif args.command == 'messages_types':
        for log in ssh_logs:
            print(f" Log: {log} \t Message type: {log.message_type}")

    elif args.command == 'stats':
        log_analyzer = SSHAnalyzer(ssh_logs)

        if args.global_duration:
            average_duration, standard_deviation = log_analyzer.calculate_duration()
            print(f'Average duration: {average_duration} seconds')
            print(f'Standard deviation: {standard_deviation} seconds')
            print()

        if args.users_duration:
            for user, average_duration, standard_deviation in log_analyzer.calculate_durations_for_users():
                print(f'User: {user}')
                print(f'Average duration: {average_duration} seconds')
                print(f'Standard deviation: {standard_deviation} seconds')
                print()

        if args.most_least_common_users:
            most_least_common_users = log_analyzer.find_most_least_common_users()
            print(f'Most common user: {most_least_common_users[0]}')
            print(f'Least common user: {most_least_common_users[1]}')
            print()

        if args.random_logs:
            user, random_logs = log_analyzer.get_random_logs(args.random_logs)
            print(f'Random logs for: {user}')
            for log in random_logs:
                print(log)
            print()

    elif args.command == 'brute_force':
        log_analyzer = SSHAnalyzer(ssh_logs)
        brute_force_attacks = log_analyzer.detect_brute_force(args.max_interval, args.min_attempts, args.globally)

        if args.globally:
            for ip, attempts in brute_force_attacks.items():
                print(f"IP: {ip} - Brute force attacks:")
                for attempt in attempts:
                    print(f"\tStart: {attempt.start_time}, End: {attempt.end_time}, Attempts: {attempt.attempts}")

                print()
        else:
            for user, attacks in brute_force_attacks.items():
                print(f"Brute force attacks on - User: {user}")
                for ip, attempts in attacks.items():
                    print(f"\tIP: {ip}")
                    for attempt in attempts:
                        print(f"\t\tStart: {attempt.start_time}, End: {attempt.end_time}, Attempts: {attempt.attempts}")
                print()


if __name__ == '__main__':
    main()
