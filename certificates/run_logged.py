"""Run one certificate script and write its log with a full header.

Usage (from the folder of the script):
    python3 ../run_logged.py --log LOGFILE [--params TEXT] [--hash-after FILE]... SCRIPT.py [ARGS ...]

The script is run with the same Python interpreter (sys.executable) from the current folder; its stdout and stderr are
captured. The log starts with: command, parameters, date (UTC), Python version, base git commit (`git rev-parse HEAD`)
and whether the script is committed unchanged / has uncommitted changes / is not yet committed, sha256 of the script,
wall time, exit status; then the output. Files named by --hash-after (outputs written by the script, e.g. seeds.json)
get their sha256 recorded after the run. The exit status of this runner is that of the script.
Nothing here enters any mathematical decision."""
import argparse, datetime, hashlib, os, subprocess, sys, time


def sha256(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def git(*args):
    try:
        return subprocess.run(['git', *args], capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def script_status(path):
    if git('rev-parse', '--is-inside-work-tree') != 'true':
        return 'not in a git repository'
    if git('ls-files', '--error-unmatch', path) is None:
        return 'script not yet committed (untracked)'
    if git('status', '--porcelain', '--', path):
        return 'uncommitted changes in the script'
    return 'script committed, unchanged since this commit'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--log', required=True)
    ap.add_argument('--params', default='none (see the script docstring)')
    ap.add_argument('--hash-after', action='append', default=[])
    ap.add_argument('script')
    ap.add_argument('args', nargs=argparse.REMAINDER)
    a = ap.parse_args()
    top = git('rev-parse', '--show-toplevel')
    folder = os.path.relpath(os.getcwd(), top) if top else os.getcwd()
    head = git('rev-parse', 'HEAD') or 'unknown'
    status = script_status(a.script)
    digest = sha256(a.script)
    date = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
    t0 = time.perf_counter()
    p = subprocess.run([sys.executable, a.script, *a.args], capture_output=True, text=True)
    wall = time.perf_counter() - t0
    hdr = [
        f'command: cd {folder} && python3 {" ".join([a.script, *a.args])}',
        f'parameters: {a.params}',
        f'date: {date}',
        f'python: Python {sys.version.split()[0]} ({sys.implementation.name})',
        f'base commit: {head} (git rev-parse HEAD); {status}',
        f'sha256: {digest}  {a.script}',
    ]
    for f in a.hash_after:
        hdr.append(f'sha256 after run: {sha256(f)}  {f}')
    hdr += [f'wall time: {wall:.3f} s', f'exit status: {p.returncode}', '--- output (stdout) ---']
    body = p.stdout
    if p.stderr:
        body += ('' if body.endswith('\n') or not body else '\n') + '--- stderr ---\n' + p.stderr
    with open(a.log, 'w') as f:
        f.write('\n'.join(hdr) + '\n' + body + ('' if body.endswith('\n') else '\n'))
    print(f'{a.script}: exit status {p.returncode}, wall time {wall:.3f} s, log {a.log}')
    sys.exit(p.returncode)


if __name__ == '__main__':
    main()
