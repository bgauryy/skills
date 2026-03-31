# ── dependency IOCs ───────────────────────────────────────────────────────────
COMPROMISED_AXIOS = {"1.14.1", "0.30.4"}
MALICIOUS_DEP     = "plain-crypto-js"
MALICIOUS_VER     = "4.2.1"

# ── macOS RAT ─────────────────────────────────────────────────────────────────
RAT_PATH   = "/Library/Caches/com.apple.act.mond"
RAT_SHA256 = "92ff08773995ebc8d55ec4b8e1a225d0d1e51efa4ef88b8849d0071230c9645a"

# ── Windows / Linux IOC paths ─────────────────────────────────────────────────
WIN_RAT_PATHS = [
    r"%PROGRAMDATA%\wt.exe",
    r"%TEMP%\6202033.ps1",
    r"%TEMP%\6202033.vbs",
]
LIN_RAT_PATH = "/tmp/ld.py"

# ── C2 ────────────────────────────────────────────────────────────────────────
C2_DOMAIN    = "sfrclak.com"
C2_IP        = "142.11.206.73"
C2_PORT      = "8000"
CAMPAIGN_PATH = "/6202033"

# ── related campaign packages ─────────────────────────────────────────────────
RELATED_PKGS = {
    "@shadanai/openclaw":    {"2026.3.28-2", "2026.3.28-3", "2026.3.31-1", "2026.3.31-2"},
    "@qqbrowser/openclaw-qbot": {"0.0.130"},
}

# ── known SHA256 hashes (tarballs + binaries) ─────────────────────────────────
PACKAGE_HASHES = {
    "axios-1.14.1.tgz":          "5bb67e88846096f1f8d42a0f0350c9c46260591567612ff9af46f98d1b7571cd",
    "axios-0.30.4.tgz":          "59336a964f110c25c112bcc5adca7090296b54ab33fa95c0744b94f8a0d80c0f",
    "plain-crypto-js-4.2.1.tgz": "58401c195fe0a6204b42f5f90995ece5fab74ce7c69c67a24c61a057325af668",
    "com.apple.act.mond":         RAT_SHA256,
    "stage2.ps1":                 "617b67a8e1210e4fc87c92d1d1da45a2f311c08d26e89b12307cf583c900d101",
    "ld.py":                      "fcb81618bb15edfdedfb638b4c08a2af9cac9ecfa551af135a8402bf980375cf",
}

# ── npm SHA1 integrity hashes ─────────────────────────────────────────────────
PACKAGE_SHA1 = {
    "axios@1.14.1":       "2553649f232204966871cea80a5d0d6adc700ca",
    "axios@0.30.4":       "d6f3f62fd3b9f5432f5782b62d8cfd5247d5ee71",
    "plain-crypto-js@4.2.1": "07d889e2dadce6f3910dcbc253317d28ca61c766",
}

# ── compromised npm account ───────────────────────────────────────────────────
COMPROMISED_ACCOUNT = "jasonsaayman"
ATTACKER_ACCOUNT    = "nrwise"
ATTACK_WINDOW       = "2026-03-31 00:21–03:15 UTC (~3 hrs)"

# ── filesystem walk exclusions ────────────────────────────────────────────────
SKIP_DIRS = {
    'node_modules', '.git', '.npm', '.pnpm-store', '.yarn',
    '.cache', '__pycache__', 'dist', 'build', '.venv', 'venv',
    'env', '.tox', 'vendor', 'Library', '.Trash',
}

# ── advisory references ───────────────────────────────────────────────────────
REFERENCES = [
    ("Snyk Advisory",              "https://snyk.io/blog/axios-npm-package-compromised-supply-chain-attack-delivers-cross-platform/"),
    ("Wiz Blog",                   "https://www.wiz.io/blog/axios-npm-compromised-in-supply-chain-attack"),
    ("StepSecurity Blog",          "https://www.stepsecurity.io/blog/axios-compromised-on-npm-malicious-versions-drop-remote-access-trojan"),
    ("Aikido Blog",                "https://www.aikido.dev/blog/axios-npm-compromised-maintainer-hijacked-rat"),
    ("GitHub Issue #10604",        "https://github.com/axios/axios/issues/10604"),
    ("GHSA-fw8c-xr5c-95f9",        "https://github.com/advisories/GHSA-fw8c-xr5c-95f9"),
    ("OSV MAL-2026-2306",          "https://osv.dev/vulnerability/MAL-2026-2306"),
    ("Elastic Security Gist",      "https://gist.github.com/joe-desimone/36061dabd2bc2513705e0d083a9673e7"),
]
