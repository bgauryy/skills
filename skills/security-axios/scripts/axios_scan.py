#!/usr/bin/env python3
import datetime, os, subprocess, sys

from scanners import find_and_scan
from ioc_check import check_iocs
from report import build_html


def main():
    print("🔍 Scanning for axios supply-chain attack (2026-03-31)...", file=sys.stderr)
    print("  Checks: package.json · package-lock.json · yarn.lock · pnpm-lock.yaml", file=sys.stderr)
    print("  Also checking: related packages, RAT SHA256, launch persistence", file=sys.stderr)

    compromised, has_axios, pkg_count, lock_count = find_and_scan()
    rat_found, rat_hash_match, rat_running, c2_active, global_crypto, launch_persist = check_iocs()
    total = len(compromised) + len(has_axios)

    print(f"\n{'='*62}", file=sys.stderr)
    print("AXIOS SUPPLY-CHAIN SCAN COMPLETE", file=sys.stderr)
    print(f"{'='*62}", file=sys.stderr)
    print(f"  package.json scanned  : {pkg_count}", file=sys.stderr)
    print(f"  lock files scanned    : {lock_count}", file=sys.stderr)
    print(f"  Compromised repos     : {len(compromised)}", file=sys.stderr)
    print(f"  All axios repos       : {total}", file=sys.stderr)
    print(f"  RAT binary            : {'FOUND ⚠' if rat_found else 'Not found ✓'}", file=sys.stderr)
    if rat_found:
        print(f"  RAT SHA256 match      : {'YES — confirmed IOC ⚠' if rat_hash_match else 'NO (unknown binary)'}", file=sys.stderr)
    print(f"  RAT process (pgrep)   : {'RUNNING ⚠' if rat_running else 'No ✓'}", file=sys.stderr)
    print(f"  C2 connection (lsof)  : {'ACTIVE ⚠' if c2_active else 'None ✓'}", file=sys.stderr)
    print(f"  plain-crypto-js (npm) : {'FOUND ⚠' if global_crypto else 'No ✓'}", file=sys.stderr)
    print(f"  Launch persistence    : {'FOUND ⚠' if launch_persist else 'No ✓'}", file=sys.stderr)

    if compromised:
        print(f"\n  ⚠ COMPROMISED REPOS:", file=sys.stderr)
        for r in compromised:
            print(f"    {r['project']}  [{', '.join(r.get('sources',[]))}]", file=sys.stderr)
            print(f"       {r['path']}", file=sys.stderr)
            rel = r.get('related_pkgs', [])
            if rel:
                print(f"       Related: {', '.join(f'{p}@{v}' for p, v in rel)}", file=sys.stderr)
    else:
        print("\n  ✅ No compromised versions found.", file=sys.stderr)
    print(f"{'='*62}\n", file=sys.stderr)

    now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    hostname = os.uname().nodename

    html = build_html(
        compromised, has_axios, pkg_count, lock_count,
        rat_found, rat_hash_match, rat_running, c2_active, global_crypto, launch_persist,
        now, hostname,
    )

    ts = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    out = f"/tmp/axios-security-report-{ts}.html"
    open(out, 'w').write(html)
    print(f"📊 Report: {out}", file=sys.stderr)
    subprocess.run(['open', out])
    print("✅ Opened in browser.", file=sys.stderr)


if __name__ == "__main__":
    main()
