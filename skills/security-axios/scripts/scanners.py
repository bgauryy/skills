import json, os, re
from constants import (
    COMPROMISED_AXIOS, MALICIOUS_DEP, MALICIOUS_VER,
    RELATED_PKGS, SKIP_DIRS,
)


def clean_ver(v):
    return v.lstrip('^~>=< ').split(' ')[0] if v else None


def is_compromised_axios(v):
    return clean_ver(v) in COMPROMISED_AXIOS


def quick_hit(path, *needles):
    try:
        data = open(path, 'rb').read(512_000)
        return any(n.encode() in data for n in needles)
    except Exception:
        return False


def check_related_pkgs(all_deps):
    hits = []
    for pkg, bad_vers in RELATED_PKGS.items():
        ver = all_deps.get(pkg)
        if ver and clean_ver(ver) in bad_vers:
            hits.append((pkg, clean_ver(ver)))
    return hits


def _related_needles():
    """Bytes-grep needles for all related campaign packages (both scoped name and bare name)."""
    needles = []
    for p in RELATED_PKGS:
        needles.append(p)                  # full: @shadanai/openclaw
        needles.append(p.split('/')[-1])   # bare: openclaw
    return needles


def scan_package_json(path):
    needles = ['axios', MALICIOUS_DEP] + _related_needles()
    if not quick_hit(path, *needles):
        return None
    try:
        data = json.load(open(path, encoding='utf-8', errors='ignore'))
    except Exception:
        return None
    all_deps = {}
    for s in ['dependencies', 'devDependencies', 'peerDependencies', 'optionalDependencies']:
        all_deps.update(data.get(s, {}))
    axios_ver  = all_deps.get('axios')
    crypto_ver = all_deps.get(MALICIOUS_DEP)
    related    = check_related_pkgs(all_deps)
    if not axios_ver and not crypto_ver and not related:
        return None
    return {
        'source': 'package.json', 'axios': axios_ver, 'crypto_ver': crypto_ver,
        'related_pkgs': related,
        'compromised': is_compromised_axios(axios_ver) or
                       (crypto_ver and clean_ver(crypto_ver) == MALICIOUS_VER) or
                       bool(related),
        'project_name': data.get('name') or '',
    }


def scan_package_lock(path):
    needles = ['axios', MALICIOUS_DEP] + _related_needles()
    if not quick_hit(path, *needles):
        return None
    try:
        data = json.load(open(path, encoding='utf-8', errors='ignore'))
    except Exception:
        return None
    pkgs = data.get('packages', {})
    axios_entry  = pkgs.get('node_modules/axios') or pkgs.get('node_modules\\axios')
    crypto_entry = pkgs.get(f'node_modules/{MALICIOUS_DEP}')
    if not axios_entry:
        deps = data.get('dependencies', {})
        axios_entry  = deps.get('axios')
        crypto_entry = deps.get(MALICIOUS_DEP)
    related = []
    for pkg, bad_vers in RELATED_PKGS.items():
        entry = pkgs.get(f'node_modules/{pkg}') or (data.get('dependencies', {}).get(pkg))
        if entry:
            v = (entry if isinstance(entry, dict) else {}).get('version')
            if v and v in bad_vers:
                related.append((pkg, v))
    if not axios_entry and not crypto_entry and not related:
        return None
    axios_ver  = (axios_entry or {}).get('version')
    crypto_ver = (crypto_entry or {}).get('version')
    return {
        'source': 'package-lock.json', 'axios': axios_ver, 'crypto_ver': crypto_ver,
        'related_pkgs': related,
        'compromised': is_compromised_axios(axios_ver) or
                       (crypto_ver and clean_ver(crypto_ver) == MALICIOUS_VER) or
                       bool(related),
        'project_name': data.get('name') or '',
    }


def _yarn_resolved_ver(text, pkg_name):
    """Extract resolved version for a package from yarn.lock text."""
    m = re.search(
        rf'^(?:"?){re.escape(pkg_name)}@[^":\n]*(?:"?):\s*\n(?:.*\n)*?\s+version[:\s]+"?([\d][^\s"]+)"?',
        text, re.MULTILINE
    )
    return m.group(1).strip().strip('"') if m else None


def scan_yarn_lock(path):
    needles = ['axios', MALICIOUS_DEP] + _related_needles()
    if not quick_hit(path, *needles):
        return None
    try:
        text = open(path, encoding='utf-8', errors='ignore').read()
    except Exception:
        return None

    findings = []
    # axios compromised versions
    for m in re.finditer(
        r'^(?:"?)(axios@[^":\n]+)(?:"?):\s*\n(?:.*\n)*?\s+version[:\s]+"?([\d.]+)"?',
        text, re.MULTILINE
    ):
        ver = m.group(2).strip().strip('"')
        if is_compromised_axios(ver):
            findings.append({'source': 'yarn.lock', 'axios': ver, 'crypto_ver': None,
                              'related_pkgs': [], 'compromised': True, 'project_name': ''})

    # plain-crypto-js
    crypto_found = bool(re.search(rf'^"{MALICIOUS_DEP}@|^{MALICIOUS_DEP}@', text, re.MULTILINE))
    crypto_ver = _yarn_resolved_ver(text, MALICIOUS_DEP) if crypto_found else None

    # related campaign packages
    related = []
    for pkg, bad_vers in RELATED_PKGS.items():
        v = _yarn_resolved_ver(text, pkg)
        if v and v in bad_vers:
            related.append((pkg, v))

    if not findings and not crypto_found and not related:
        return None

    if not findings:
        findings.append({'source': 'yarn.lock', 'axios': None, 'crypto_ver': crypto_ver,
                         'related_pkgs': related,
                         'compromised': (clean_ver(crypto_ver) == MALICIOUS_VER if crypto_ver else bool(crypto_found)) or bool(related),
                         'project_name': ''})
    else:
        findings[0]['crypto_ver'] = crypto_ver
        findings[0]['related_pkgs'] = related
        if (crypto_ver and clean_ver(crypto_ver) == MALICIOUS_VER) or related:
            findings[0]['compromised'] = True
    return findings[0]


def _pnpm_pkg_ver(text, pkg_name):
    """Extract resolved version for a package from pnpm-lock.yaml text.
    Handles both v5/v6 (/pkg@ver) and v9 (pkg@ver) formats, strips peer suffixes."""
    escaped = re.escape(pkg_name)
    for m in re.finditer(rf'^\s+(?:/)?{escaped}[@/]([\d][^\s:@\n]+)', text, re.MULTILINE):
        return m.group(1).split('_')[0]
    return None


def scan_pnpm_lock(path):
    needles = ['axios', MALICIOUS_DEP] + _related_needles()
    if not quick_hit(path, *needles):
        return None
    try:
        text = open(path, encoding='utf-8', errors='ignore').read()
    except Exception:
        return None

    axios_ver  = None
    crypto_ver = None

    # axios — only flag if compromised version
    for m in re.finditer(r'^\s+(?:/)?axios[@/]([\d][^\s:@\n]+)', text, re.MULTILINE):
        v = m.group(1).split('_')[0]
        if is_compromised_axios(v):
            axios_ver = v
            break

    crypto_ver = _pnpm_pkg_ver(text, MALICIOUS_DEP)

    # related campaign packages
    related = []
    for pkg, bad_vers in RELATED_PKGS.items():
        v = _pnpm_pkg_ver(text, pkg)
        if v and v in bad_vers:
            related.append((pkg, v))

    if not axios_ver and not crypto_ver and not related:
        return None
    return {
        'source': 'pnpm-lock.yaml', 'axios': axios_ver, 'crypto_ver': crypto_ver,
        'related_pkgs': related,
        'compromised': is_compromised_axios(axios_ver) or
                       (crypto_ver and clean_ver(crypto_ver) == MALICIOUS_VER) or
                       bool(related),
        'project_name': '',
    }


def find_and_scan():
    compromised, has_axios = [], []
    pkg_count = 0
    lock_count = 0
    for root, dirs, files in os.walk(os.path.expanduser("~"), followlinks=False):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        fset = set(files)
        scanners = []
        if 'package.json'       in fset: scanners.append(('package.json',       scan_package_json))
        if 'package-lock.json'  in fset: scanners.append(('package-lock.json',  scan_package_lock))
        if 'yarn.lock'          in fset: scanners.append(('yarn.lock',           scan_yarn_lock))
        if 'pnpm-lock.yaml'     in fset: scanners.append(('pnpm-lock.yaml',      scan_pnpm_lock))
        if not scanners:
            continue
        repo_result = None
        sources_hit = []
        for fname, scanner in scanners:
            path = os.path.join(root, fname)
            if fname == 'package.json': pkg_count += 1
            else: lock_count += 1
            r = scanner(path)
            if not r:
                continue
            sources_hit.append(r['source'])
            if repo_result is None:
                repo_result = {
                    'path': path, 'repo_dir': root,
                    'project': r.get('project_name') or os.path.basename(root),
                    'axios': r.get('axios'), 'plain_crypto_js': r.get('crypto_ver'),
                    'related_pkgs': r.get('related_pkgs', []),
                    'compromised': r.get('compromised', False), 'sources': [],
                    'plain_installed': os.path.exists(os.path.join(root, 'node_modules', MALICIOUS_DEP)),
                    'setup_js_present': os.path.exists(os.path.join(root, 'node_modules', MALICIOUS_DEP, 'setup.js')),
                }
            else:
                if r.get('compromised'): repo_result['compromised'] = True
                if r.get('axios') and not repo_result['axios']: repo_result['axios'] = r['axios']
                if r.get('crypto_ver') and not repo_result['plain_crypto_js']: repo_result['plain_crypto_js'] = r['crypto_ver']
                repo_result['related_pkgs'] = list(set(repo_result.get('related_pkgs', []) + r.get('related_pkgs', [])))
            repo_result['sources'] = sources_hit
        if repo_result:
            (compromised if repo_result['compromised'] else has_axios).append(repo_result)
    return compromised, has_axios, pkg_count, lock_count
