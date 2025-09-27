from ipaddress import IPv4Address

from ssh_user import SSHUser
from ssh_log_journal import SSHLogJournal
from datetime import datetime
from ssh_entry import MessageType
from pprint import pprint

def main():
    journal = SSHLogJournal()
    journal.append("Jan 1 00:00:00 localhost sshd[1234]: Accepted password for user1 from 192.123.241.23 port 1234 ssh2")
    journal.append("Jan 2 00:00:00 localhost sshd[1234]: Failed password for user2 from port 1412 ssh2")
    journal.append("Jan 3 00:00:00 localhost sshd[1234]: error: message from 123.123.123.123")
    journal.append("Jan 4 00:00:00 localhost sshd[1234]: Other message from")
    journal.append("Jan 5 00:00:00 localhost sshd[1234]: Accepted password for user3 from port 1414 ssh2")
    journal.append("Jan 6 00:00:00 localhost sshd[1234]: Failed password for user4 from 220.200.200.0 port 1534 ssh2")
    journal.append("Jan 6 06:55:46 LabSZ sshd[24200]: Invalid user webmaster from 173.234.31.186")
    journal.append("Jan 6 06:55:46 LabSZ sshd[24200]: input_userauth_request: invalid user webmaster [preauth]")
    journal.append("Jan 6 07:08:30 LabSZ sshd[24208]: Failed password for invalid user webmaster from 173.234.31.186 port 39257 ssh2")
    journal.append("Jan 6 07:51:15 LabSZ sshd[24324]: error: Received disconnect from 195.154.37.122: 3: com.jcraft.jsch.JSchException: Auth fail [preauth]")




    users = [SSHUser("user1", "Jan 1 00:00:00"), SSHUser("user2", "Jan 1 00:00:00")]

    combined = journal[:] + users

    for entry in combined:
        print(entry.validate())

    print()

    for entry in journal._ssh_entries:
        print(entry.has_ipv4)

    pprint(journal[:2])
    pprint(journal[:IPv4Address("200.200.200.200")])
    pprint(journal[IPv4Address("155.15.15.15"):IPv4Address("200.200.200.200")])
    pprint(journal[:datetime(2024, 1, 4, 0, 0, 0)])
    pprint(journal.get_entries_by_type(MessageType.CORRECT_PASSWORD))
    pprint(journal[:])

    for entry in journal:
        print(entry.type)


if __name__ == "__main__":
    main()
