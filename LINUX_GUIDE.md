# Linux Server Support — Hands-on Guide
Ubuntu/Debian oriented. Use a local VM, WSL or your own Ubuntu machine. Do not run administrative examples on company systems without authorization.

## 1. Set up your practice workspace
```bash
python3 --version
bash --version
git --version
command -v curl
command -v ss
bash bash/00_setup_lab.sh
cd lab-work
pwd
ls -lah
```
For command reference: `man ls`, `ls --help`, `help cd`, `type grep`, `apropos network`.
If packages are missing, ask your admin or in your own disposable Ubuntu VM use `sudo apt update` then `sudo apt install tree curl iproute2 procps git python3 openssh-client`. Review the proposed package changes before accepting.

## 2. Files, folders and search
| Command | Purpose / practice |
|---|---|
| pwd; ls -lah; cd ..; cd ~ | Navigate and inspect |
| mkdir -p practice/sub | Create nested folders |
| touch practice/a.txt | Create empty file |
| printf 'hello\n' > practice/a.txt | Write/replace content |
| printf 'world\n' >> practice/a.txt | Append |
| cp -v practice/a.txt practice/sub/copy.txt | Copy |
| mv -v practice/sub/copy.txt practice/sub/renamed.txt | Move/rename |
| ln -s a.txt practice/link.txt | Symbolic link (target relative to link directory) |
| stat practice/a.txt; file practice/a.txt | Metadata and type |
| find practice -type f -name '*.txt' | Locate text files |
| du -sh practice; df -h . | Folder and filesystem capacity |
| rm -i practice/link.txt | Delete only this lab link; confirm |
| rmdir EMPTY_DIRECTORY | Remove empty directory only |
Run `bash ../bash/01_files_permissions.sh` from lab-work. Avoid recursive deletion of unverified paths. Use quotes around variables and filenames.

## 3. Read, filter, parse logs
| Command | Purpose |
|---|---|
| cat logs/app.log; less logs/app.log | Read logs |
| head -n 3 logs/app.log; tail -n 3 logs/app.log | First/last lines |
| tail -f logs/app.log | Live follow; Ctrl+C to stop |
| grep -in 'error' logs/app.log | Case-insensitive error line numbers |
| grep -E 'ERROR\|WARN' logs/app.log | Extended regex alternatives |
| grep -c 'ERROR' logs/app.log | Count matching lines |
| awk '{print $3}' logs/app.log | Extract severity |
| sort; uniq -c | Sort and count duplicates (use a pipe) |
| cut -d' ' -f3 logs/app.log | Extract delimited column |
| sed -n '1,3p' logs/app.log | Print a range |
| wc -l logs/app.log | Count lines |
| grep ERROR logs/app.log > errors.txt | Store filtered errors |
| awk '{print $3}' logs/app.log \| sort \| uniq -c | Count severity categories |
| command 2> error.txt; command > output.txt 2>&1 | Redirect stderr / both streams |
| tee report.txt | Write and display piped input |
Run `bash ../bash/02_log_analysis.sh` and explain the error count.

## 4. Permissions, ownership and users
| Command | Purpose |
|---|---|
| whoami; id; groups | Identify current user/groups |
| ls -l; stat -c '%a %U %G' practice/a.txt | Inspect permissions |
| chmod 600 practice/a.txt | Owner read/write only |
| chmod u+x ../bash/01_files_permissions.sh | Owner executable |
| chmod 750 practice | Owner rwx, group rx, others none |
| umask | View default permission mask |
| getent passwd "$(whoami)" | Inspect own account |
| sudo -l | Inspect permitted sudo commands (may prompt) |
Know r=4, w=2, x=1. Directory x means traversal, not script execution.
VM-only/admin examples: `sudo adduser trainee`, `sudo usermod -aG GROUP trainee`, `sudo chown trainee:GROUP FILE`. Understand ownership, service accounts, and least privilege before changing anything. Never use chmod 777 as a generic fix.

## 5. System health and resource monitoring
| Command | Purpose |
|---|---|
| uname -a; cat /etc/os-release; hostname | OS/kernel/host |
| uptime; date -Is | Load and timestamp |
| lscpu; nproc | CPU |
| free -h; vmstat 1 5 | Memory, CPU, I/O trends |
| df -hT; df -i; du -sh . | Filesystem size/type/inodes |
| lsblk; findmnt | Disks and mounts |
| top; ps aux | Interactive / snapshot processes |
| ps -eo pid,comm,%cpu,%mem --sort=-%cpu \| head -n 10 | Busy processes |
| ps -eo pid,comm,%mem --sort=-%mem \| head -n 10 | High memory processes |
Run `bash ../bash/03_health_check.sh` and `bash ../bash/07_disk_alert.sh 80`.
Interpret high load relative to CPU count; low free memory alone may be normal (look at available memory); compare disk usage and inode usage.

## 6. Process and job management
```bash
sleep 120 &
pid=$!
jobs -l
ps -p "$pid" -o pid,ppid,stat,etime,comm
kill -TERM "$pid"
wait "$pid" || true
```
`pgrep -a python3` searches processes; `kill -l` lists signals; `nice -n 10 COMMAND` starts with lower priority; `nohup COMMAND > output.log 2>&1 &` may survive terminal exit. Prefer graceful termination. Never signal unrelated processes; SIGKILL is a last resort. Run process lab 05.

## 7. Networking and local application support
| Command | Purpose |
|---|---|
| ip -brief addr; ip route | Interface addresses and routes |
| ss -lnt | Listening TCP ports |
| ss -lnu | Listening UDP ports |
| ss -tan | TCP connections |
| hostname -I | Local IP addresses |
| getent hosts localhost | Name resolution |
| ping -c 3 127.0.0.1 | Connectivity (ICMP may be blocked) |
| curl -I http://127.0.0.1:8000/ | HTTP headers, when app is running |
| curl -sS -o /dev/null -w '%{http_code}\n' URL | HTTP status |
| curl -v URL | Verbose diagnosis; redact auth headers |
Use only approved destinations. In lab 06, a Python HTTP service binds to localhost only, uses an automatically selected unused port, requests a known page, checks HTTP 200 and 404, and safely stops its own process.
Troubleshooting order: confirm host, DNS, route, listening port, HTTP status, process logs, app dependencies. A timeout, refused connection, 404 and 500 suggest different layers.

## 8. Linux services and logs
On a systemd Linux VM (containers/WSL may not support systemd):
```bash
systemctl --version
systemctl list-units --type=service --state=running
systemctl --failed
systemctl status ssh --no-pager
journalctl -u ssh -n 30 --no-pager
journalctl -p warning -b -n 30 --no-pager
```
Some logs need authorized permissions. Service names differ (ssh vs sshd). Only with approval and a recovery plan: `sudo systemctl restart SERVICE`, `sudo systemctl enable SERVICE`. First inspect status, configuration, dependencies and impact. Recheck service health and logs after any approved change. Do not blindly restart production or SSH services.

## 9. Remote access and secure transfers
Practice on an authorized training VM only (replace placeholders):
```bash
ssh USER@TRAINING_HOST
ssh -i ~/.ssh/YOUR_TRAINING_KEY USER@TRAINING_HOST
scp lab-work/reports/health.txt USER@TRAINING_HOST:~/training-health.txt
rsync -av --dry-run lab-work/ USER@TRAINING_HOST:~/training-copy/
```
Verify the host-key fingerprint through a trusted channel. Never share private keys, passphrases or credentials. Review dry runs before transferring. Do not change SSH/firewall settings remotely without an approved recovery method. On approved VMs, read-only inspection: `sudo ufw status verbose`, `sudo ss -lntp`.

## 10. Backup, restore and integrity
```bash
tar -czf example-backup.tar.gz practice/
tar -tzf example-backup.tar.gz
mkdir -p restore
tar -xzf example-backup.tar.gz -C restore
diff -r practice restore/practice
sha256sum example-backup.tar.gz
```
Run lab 04. Verify restored content, not just archive creation. Extract only archives you trust, in an isolated directory. Follow approved retention and encryption rules.

## 11. Bash scripting essentials
- Shebang: #!/usr/bin/env bash; `set -euo pipefail` for fail-fast behavior; handle expected nonzero exit codes explicitly.
- Variables: `name="Om"; printf '%s\n' "$name"`; always quote variables.
- Arguments: `$1`, `$#`, `"$@"`; exit 0 success, nonzero failure; `$?` previous status.
- Decisions: `if [[ -f "$file" ]]; then ...; fi`; loops: `for file in *.log; do ...; done`.
- Functions: `log() { printf '%s %s\n' "$(date -Is)" "$*"; }`.
- Command substitution: `now=$(date -Is)`; pipelines with `|`; redirection; traps for cleanup.
- Validation: `bash -n SCRIPT.sh`, `bash -x SCRIPT.sh` (avoid tracing secrets); optional ShellCheck.
- Cron: `crontab -l` read current jobs; example scheduling syntax `0 9 * * * /absolute/path/to/script.sh` (only install after approval; use logging and explicit environment; no production jobs here).

## 12. Git, project setup and Python
```bash
git status
git log --oneline -5
git diff
git switch -c practice/linux-labs
python3 -m venv .venv
source .venv/bin/activate
python3 --version
python3 -m unittest discover -s python -p 'test_*.py' -v
deactivate
```
When dependencies are provided by a project, review requirements and use its lockfile or approved dependency source. `python3 -m pip install -r requirements.txt` only in intended environment. Do not commit .env, tokens, logs or private keys. Use `git diff --cached` before commits and push to your own repo only.

## 13. Troubleshooting practice scenarios
| Symptom | First checks | Next step |
|---|---|---|
| App won't start | logs, process status, port, config | Reproduce locally; isolate missing dependency |
| Port in use | ss -lnt; identify owning process | Confirm intended service; do not blindly kill |
| HTTP 404 | path and routing, access log | Check endpoint/path |
| HTTP 500 | app logs, recent deploy, dependencies | Escalate with stack trace/redacted context |
| Disk nearly full | df -h; df -i; du -sh | Identify growth; propose approved cleanup/rotation |
| Memory pressure | free -h; vmstat; ps | Check trends and process memory; escalate |
| Permission denied | whoami; id; ls -l; directory permissions | Fix only intended owner/mode, with approval |
| SSH fails | authorized host, route, port, username, host key | Validate access; escalate to admin |
| Service failed | systemctl status; journalctl -u SERVICE | Understand root cause; approved fix/rollback |
Run lab 08 and complete an incident report with observations, suspected cause, action, verification, and escalation.

## 14. Practice milestones
1. Explain at least 30 Linux commands, run them locally, record output.
2. Read and explain all scripts before using them; alter a safe threshold and show the result.
3. Demonstrate a permission error, identify the cause and restore the lab file mode.
4. Analyze sample logs, verify backup restore and stop a process you own.
5. Demonstrate a localhost HTTP 200/404 response and interpret it.
6. Explain Day 2 Python functions, tests and edge cases; record your own outputs.
7. Create a Git branch, commit the reviewed practice work and open a PR for mentor review.
