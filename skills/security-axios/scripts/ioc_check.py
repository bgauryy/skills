import os, subprocess, hashlib
from constants import RAT_PATH, RAT_SHA256, MALICIOUS_DEP, C2_DOMAIN, C2_IP
from scanners import quick_hit


def sha256_file(path):
    try:
        h = hashlib.sha256()
        with open(path, 'rb') as f:
            for chunk in iter(lambda: f.read(65536), b''):
                h.update(chunk)
        return h.hexdigest()
    except Exception:
        return None


def check_iocs():
    rat_found = os.path.exists(RAT_PATH)
    rat_hash_match = False
    rat_running = False
    c2_active = False
    global_crypto = False
    launch_persist = False

    if rat_found:
        h = sha256_file(RAT_PATH)
        rat_hash_match = (h == RAT_SHA256) if h else False

    # pgrep excludes its own PID — safe from FP unlike ps aux | grep
    try:
        r = subprocess.run(['pgrep', '-f', RAT_PATH], capture_output=True, text=True, timeout=5)
        rat_running = r.returncode == 0 and bool(r.stdout.strip())
    except Exception:
        pass

    try:
        r = subprocess.run(['lsof', '-i'], capture_output=True, text=True, timeout=5)
        c2_active = C2_DOMAIN.split('.')[0] in r.stdout or C2_IP in r.stdout
    except Exception:
        pass

    for cmd in [['npm', 'list', '-g', '--depth=0'], ['yarn', 'global', 'list'], ['pnpm', 'list', '-g']]:
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
            if MALICIOUS_DEP in r.stdout:
                global_crypto = True
                break
        except Exception:
            pass

    for d in [
        os.path.expanduser('~/Library/LaunchAgents'),
        '/Library/LaunchAgents',
        '/Library/LaunchDaemons',
    ]:
        try:
            if os.path.isdir(d):
                for f in os.listdir(d):
                    fp = os.path.join(d, f)
                    if os.path.isfile(fp) and quick_hit(fp, 'act.mond', 'sfrclak', '142.11.206.73'):
                        launch_persist = True
                        break
        except Exception:
            pass
        if launch_persist:
            break

    return rat_found, rat_hash_match, rat_running, c2_active, global_crypto, launch_persist
