import click
from ssh_reader import ssh_reader
from ssh_analyzer import SSHAnalyzer
from logging_info import configure_logging


@click.group(help='SSH Log Analyzer')
@click.option('--log-file', type=str, required=True, help='The path to the log file')
@click.option('--log-level', type=click.Choice(['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']), default='DEBUG',
              help='Minimal logging level (default: DEBUG)')
@click.pass_context
def cli(ctx, log_file, log_level):
    ctx.ensure_object(dict)
    ctx.obj['LOG_FILE'] = log_file
    configure_logging(log_level)
    ctx.obj['SSH_LOGS'] = ssh_reader(log_file)


@cli.command(help='Display all IPv4 addresses found in the log file')
@click.pass_context
def ipv4s(ctx):
    ssh_logs = ctx.obj['SSH_LOGS']
    for log in ssh_logs:
        print(f" Log: {log} \t IPv4: {log.get_ipv4s_from_log}")


@cli.command(help='Display all users found in the log file')
@click.pass_context
def users(ctx):
    ssh_logs = ctx.obj['SSH_LOGS']
    for log in ssh_logs:
        print(f" Log: {log} \t User: {log.user}")


@cli.command(help='Display list of message types found in the log file')
@click.pass_context
def messages_types(ctx):
    ssh_logs = ctx.obj['SSH_LOGS']
    for log in ssh_logs:
        print(f" Log: {log} \t Message type: {log.message_type}")


@cli.command(help='Display statistics for the log file')
@click.option('--random-logs', type=int, help='Display given number of random logs for a random user')
@click.option('--global-duration', is_flag=True, help='Display global duration statistics')
@click.option('--users-duration', is_flag=True, help='Display duration statistics for each user')
@click.option('--most-least-common-users', is_flag=True, help='Display most and least common users')
@click.pass_context
def stats(ctx, random_logs, global_duration, users_duration, most_least_common_users):
    log_analyzer = SSHAnalyzer(ctx.obj['SSH_LOGS'])

    if global_duration:
        average_duration, standard_deviation = log_analyzer.calculate_duration()
        print(f'Average duration: {average_duration} seconds')
        print(f'Standard deviation: {standard_deviation} seconds')
        print()

    if users_duration:
        for user, average_duration, standard_deviation in log_analyzer.calculate_durations_for_users():
            print(f'User: {user}')
            print(f'Average duration: {average_duration} seconds')
            print(f'Standard deviation: {standard_deviation} seconds')
            print()

    if most_least_common_users:
        most_least_common_users = log_analyzer.find_most_least_common_users()
        print(f'Most common user: {most_least_common_users[0]}')
        print(f'Least common user: {most_least_common_users[1]}')
        print()

    if random_logs:
        user, random_logs = log_analyzer.get_random_logs(random_logs)
        print(f'Random logs for: {user}')
        for log in random_logs:
            print(log)
        print()


@cli.command(help='Detect brute-force attacks')
@click.argument('max_interval', type=int)
@click.argument('min_attempts', type=int)
@click.option('--globally', is_flag=True, help='Display for single user brute-force attacks')
@click.pass_context
def brute_force(ctx, max_interval, min_attempts, globally):
    log_analyzer = SSHAnalyzer(ctx.obj['SSH_LOGS'])
    brute_force_attacks = log_analyzer.detect_brute_force(max_interval, min_attempts, globally)

    if globally:
        for ip, attempts in brute_force_attacks.items():
            print(f"IP: {ip} - Brute force attacks:")
            for attempt in attempts:
                print(f"\tStart: {attempt.start_time}, End: {attempt.end_time}, Attempts: {attempt.attempts}")

            print()
    else:
        for user, attacks in brute_force_attacks.items():
            print(f"User: {user} - Brute force attacks on:")
            for ip, attempts in attacks.items():
                print(f"\tIP: {ip}")
                for attempt in attempts:
                    print(f"\t\tStart: {attempt.start_time}, End: {attempt.end_time}, Attempts: {attempt.attempts}")
            print()


if __name__ == '__main__':
    cli(obj={})
