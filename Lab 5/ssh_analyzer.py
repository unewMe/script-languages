from collections import defaultdict
from itertools import chain
from typing import Iterable, Dict, List
from datetime import datetime
from helpers.ssh_entry import SSHEntry, MessageType
import random
from statistics import mean, stdev
from helpers.ssh_entry import MessageType


class BruteForceAttempt:
    """Class representing a brute-force attack attempt."""
    start_time: datetime
    end_time: datetime
    attempts: int

    def __init__(self, start_time):
        self.start_time = start_time
        self.end_time = start_time
        self.attempts = 1


class SSHAnalyzer:
    user_logs: dict[str, list[SSHEntry]]

    def __init__(self, ssh_entries: list[SSHEntry]):
        self.user_logs = defaultdict(list)
        for entry in ssh_entries:
            if entry.user:
                self.user_logs[entry.user].append(entry)

    def get_random_logs(self, n: int) -> tuple[str, list[SSHEntry]]:
        """ Returns n random logs from the logs."""

        if n < 1:
            raise ValueError("Number of logs must be greater than 0")

        random_user = random.choice(list(self.user_logs.keys()))
        selected_logs = random.sample(self.user_logs[random_user], n) if len(self.user_logs[random_user]) > n else \
        self.user_logs[random_user]

        return random_user, selected_logs

    def __calculate_duration(self, ssh_entries: dict[str, list[SSHEntry]]) -> tuple[float, float]:
        """Calculates the average duration and standard deviation of the sessions for the given users."""
        durations = []
        for user, logs in ssh_entries.items():
            sessions = []
            for log in logs:
                if 'session opened' in log.message:
                    sessions.append(('start', log.timestamp))
                elif 'session closed' in log.message:
                    sessions.append(('end', log.timestamp))

            # Sorts the sessions by start and end times
            sessions.sort(key=lambda x: x[1])

            # Initializing variables for start and end times
            start_time = None
            for session in sessions:
                if session[0] == 'start':
                    start_time = session[1]
                elif session[0] == 'end' and start_time is not None:
                    # Calculating the duration and adding it to the list
                    duration = (session[1] - start_time).total_seconds()
                    durations.append(duration)
                    start_time = None  # Resetting the start time for the next session

        # Calculating the average duration and standard deviation

        average_duration = 0
        standard_deviation = 0

        if len(durations) > 1:
            average_duration = mean(durations)
            standard_deviation = stdev(durations)
        elif durations:
            average_duration = durations[0]

        return average_duration, standard_deviation

    def calculate_duration(self) -> tuple[float, float]:
        """Calculates the average duration and standard deviation of the sessions for all users."""
        return self.__calculate_duration(self.user_logs)

    def calculate_durations_for_users(self) -> Iterable[tuple[str, float, float]]:
        """Calculates the average duration and standard deviation of the sessions for each user."""
        for user, logs in self.user_logs.items():
            average_duration, standard_deviation = self.__calculate_duration({user: logs})
            yield user, average_duration, standard_deviation

    def find_most_least_common_users(self) -> tuple[str, str]:
        """Finds the most and least common users based on the number of logins"""
        user_login_count = {user: len_logs for user, logs in self.user_logs.items() if (
            len_logs := len([log for log in logs if log.message_type == MessageType.LOGIN_SUCCESS])) > 0}
        most_common = max(user_login_count, key=user_login_count.get)
        least_common = min(user_login_count, key=user_login_count.get)
        return most_common, least_common

    def login_attempts(self, entries: List[SSHEntry], max_interval: int) -> Dict[str, List[BruteForceAttempt]]:
        """Function counts login attempts and return dictionary with IP addresses and attempts, wchich can be considered as brute-force attacks."""

        entries = sorted(entries, key=lambda x: x.timestamp)
        # Dictionary with IP addresses as keys and list of brute-force attempts as values
        attacks_by_ip: Dict[str, List[BruteForceAttempt]] = defaultdict(list)

        for entry in entries:
            if entry.message_type == MessageType.INVALID_PASSWORD:
                # Assigning the IP address of the potential attacker
                attacker_ip = entry.get_ipv4s_from_log[0]

                # If there are no login for this IP address or the last login was more than max_interval seconds ago, we start a new login stream
                if not attacks_by_ip[attacker_ip] or (
                        entry.timestamp - attacks_by_ip[attacker_ip][-1].end_time).seconds > max_interval:
                    attacks_by_ip[attacker_ip].append(BruteForceAttempt(start_time=entry.timestamp))
                else:
                    # In other case, we increment the number of attempts
                    attack = attacks_by_ip[attacker_ip][-1]
                    attack.end_time = entry.timestamp
                    attack.attempts += 1

        return attacks_by_ip

    def __filter_by_max_attempts(self, attacks_by_ip: Dict[str, List[BruteForceAttempt]], min_count: int) -> Dict[
        str, List[BruteForceAttempt]]:
        """Filters the dictionary of brute-force attempts by the minimum number of attempts."""
        filtered_attacks = {ip: [attempt for attempt in attempts if attempt.attempts >= min_count]
                            for ip, attempts in attacks_by_ip.items()}
        return {ip: attempts for ip, attempts in filtered_attacks.items() if attempts}

    def detect_brute_force(self, max_interval: int, min_count: int, globally: bool = True) -> Dict[str, List[
        BruteForceAttempt]] | Dict[str, Dict[str, List[BruteForceAttempt]]]:
        """Detects brute-force attacks based on the number of attempts and the time interval between them."""
        if globally:
            return self.__filter_by_max_attempts(
                self.login_attempts(list(chain.from_iterable(self.user_logs.values())), max_interval), min_count)

        result = defaultdict(list)
        for user, logs in self.user_logs.items():
            if (attacks := self.__filter_by_max_attempts(self.login_attempts(logs, max_interval), min_count)):
                result[user] = attacks

        return result
