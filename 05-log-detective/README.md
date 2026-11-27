# 05 · Log Detective

Security noticed someone hammering our login page overnight. `access.log` has every request from 00:00 to 06:00 UTC on 14 June 2025, one per line:

```
2025-06-14T02:13:07Z 203.0.113.9 POST /login 401 87ms user=alice
<timestamp>          <ip>        <method> <path> <status> <time> <user>
```

A **failed login** is a `POST /login` that returned `401`.

## Your task

Between **02:00:00 and 02:59:59 UTC** (both included), one IP address made more failed logins than any other. Find that IP and how many failed logins it made **in that hour**.

Write them to `answer.txt` in this folder, on one line:

```
<ip address> <count>
```

Then run:

```bash
python check.py
```

Paste the `FLAG{...}` it prints into the test platform.

Use whatever you like: Python, `grep`/`awk`/`sort`/`uniq -c`, PowerShell's `Select-String`, a spreadsheet… The log is about 2,800 lines, so don't count by hand.

**Watch out:** some IPs fail a lot outside the hour, some get `401` on other pages, and some log in successfully a lot.
