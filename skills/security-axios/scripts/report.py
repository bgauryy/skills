from constants import (
    COMPROMISED_AXIOS, MALICIOUS_DEP, REFERENCES,
    PACKAGE_HASHES, PACKAGE_SHA1,
    C2_DOMAIN, C2_IP, C2_PORT, CAMPAIGN_PATH,
    ATTACK_WINDOW, COMPROMISED_ACCOUNT, ATTACKER_ACCOUNT,
)
from scanners import clean_ver

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;background:#0a0a0f;color:#e0e0e0;line-height:1.5}
.hdr{background:linear-gradient(135deg,#1a0000,#2d0000);border-bottom:3px solid #ff2222;padding:32px 48px}
.hdr h1{font-size:24px;color:#ff4444;font-weight:700;letter-spacing:1px}
.hdr .sub{color:#888;margin-top:6px;font-size:13px}
.ts{color:#555;font-size:12px;margin-top:4px}
.sys-ok{color:#22cc44;font-weight:600;font-size:14px;margin-top:8px}
.sys-bad{color:#ff4444;font-weight:600;font-size:14px;margin-top:8px}
.wrap{max-width:1200px;margin:0 auto;padding:32px 48px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:14px;margin-bottom:24px}
.card{background:#111118;border-radius:10px;padding:18px;border:1px solid #222}
.card.d{border-color:#ff2222;background:#1a0808}.card.w{border-color:#ff8800;background:#1a1000}
.card.i{border-color:#3388ff;background:#08101a}.card.ok{border-color:#22cc44;background:#081a0e}
.cl{font-size:11px;text-transform:uppercase;letter-spacing:1.5px;color:#666;margin-bottom:8px}
.cv{font-size:32px;font-weight:700}
.d .cv{color:#ff4444}.w .cv{color:#ff8800}.i .cv{color:#4499ff}.ok .cv{color:#22cc44}
.ioc-banner{background:#1a0000;border:2px solid #ff0000;border-radius:10px;padding:20px 24px;margin-bottom:24px;display:flex;align-items:center;gap:16px}
.ioc-banner.clear{background:#001a08;border-color:#22cc44}
.ioc-icon{font-size:32px;flex-shrink:0}
.ioc-text h2{color:#ff3333;font-size:17px}
.ioc-text.clear h2{color:#22cc44}
.ioc-text p{color:#999;font-size:13px;margin-top:4px}
.sec{margin-bottom:28px}
.sec h2{font-size:15px;font-weight:600;color:#ccc;margin-bottom:12px;border-bottom:1px solid #222;padding-bottom:8px}
table{width:100%;border-collapse:collapse;background:#0d0d14;border-radius:8px;overflow:hidden;font-size:13px}
th{background:#181820;color:#888;font-size:11px;text-transform:uppercase;letter-spacing:1px;padding:10px 14px;text-align:left}
td{padding:9px 14px;border-top:1px solid #1a1a22;color:#ccc;vertical-align:top}
tr:hover td{background:#12121a}
.badge{display:inline-block;padding:2px 8px;border-radius:4px;font-size:11px;font-weight:700;margin:1px 2px 1px 0;white-space:nowrap}
.badge-danger{background:#3a0000;color:#ff4444;border:1px solid #ff2222}
.badge-warning{background:#2a1800;color:#ff8800;border:1px solid #ff8800}
.badge-ok{background:#002a10;color:#22cc44;border:1px solid #22cc44}
.badge-info{background:#081020;color:#4499ff;border:1px solid #336699}
.path{font-family:monospace;font-size:11px;color:#888;word-break:break-all}
.ver{font-family:monospace;color:#ffaa33}
.ver-danger{font-family:monospace;color:#ff4444;font-weight:700}
.ti{background:#0d0d14;border:1px solid #333;border-radius:10px;padding:20px 24px;margin-bottom:24px}
.ti h3{color:#888;font-size:12px;text-transform:uppercase;letter-spacing:1px;margin-bottom:12px}
.ir{display:flex;justify-content:space-between;padding:6px 0;border-top:1px solid #1a1a22;font-size:13px}
.il{color:#666}.iv{font-family:monospace;color:#ff8844}
.rem{background:#0d0d14;border:1px solid #333;border-radius:10px;padding:24px;margin-bottom:24px}
.rem h3{color:#ffaa33;margin-bottom:12px;font-size:15px}
.step{display:flex;gap:14px;padding:11px 0;border-top:1px solid #1a1a22;align-items:flex-start}
.sn{background:#ff4444;color:white;width:22px;height:22px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:700;flex-shrink:0;margin-top:3px}
.step code{background:#1a1a25;padding:6px 10px;border-radius:4px;display:block;margin-top:5px;font-family:monospace;font-size:12px;color:#88aaff;word-break:break-all}
.refs{background:#0d0d14;border:1px solid #333;border-radius:10px;padding:20px 24px;margin-bottom:24px}
.refs h3{color:#888;font-size:12px;text-transform:uppercase;letter-spacing:1px;margin-bottom:12px}
.refs a{display:block;padding:5px 0;color:#4488ff;font-size:13px;text-decoration:none;border-top:1px solid #1a1a22}
.refs a:first-of-type{border-top:none}
.refs a:hover{color:#66aaff}
.foot{text-align:center;padding:24px;color:#444;font-size:12px;border-top:1px solid #1a1a22;margin-top:8px}
a{color:#4488ff}
"""


def badge(cls, text):
    return f'<span class="badge {cls}">{text}</span>'


def source_badges(sources):
    icons = {'package.json': '📦', 'package-lock.json': '🔒', 'yarn.lock': '🧶', 'pnpm-lock.yaml': '⚡'}
    return ' '.join(f'<span class="badge badge-info">{icons.get(s, "")} {s}</span>' for s in sources)


def rows_html(repos, severity):
    if not repos:
        return "<p style='color:#555;padding:16px 0'>None found.</p>"
    bc = "badge-danger" if severity == "danger" else "badge-warning"
    lbl = "COMPROMISED" if severity == "danger" else "REVIEW"
    out = ""
    for r in repos:
        ver = r.get('axios') or '—'
        vcls = "ver-danger" if clean_ver(ver) in COMPROMISED_AXIOS else "ver"
        cry = r.get('plain_crypto_js')
        cry_cell = badge("badge-danger", f"{MALICIOUS_DEP}@{cry}") if cry else "<span style='color:#444'>—</span>"
        setup_cell = badge("badge-danger", "setup.js PRESENT") if r.get('setup_js_present') else (
            badge("badge-warning", "dir exists (cleaned)") if r.get('plain_installed') else "<span style='color:#444'>No</span>"
        )
        related = r.get('related_pkgs', [])
        rel_cell = ' '.join(badge("badge-danger", f"{p}@{v}") for p, v in related) if related else "<span style='color:#444'>—</span>"
        srcs = source_badges(r.get('sources', []))
        out += f"""<tr>
          <td><strong>{r['project']}</strong></td>
          <td class="path">{r['path']}</td>
          <td><span class="{vcls}">{ver}</span></td>
          <td>{cry_cell}</td><td>{setup_cell}</td>
          <td>{rel_cell}</td>
          <td>{srcs}</td>
          <td>{badge(bc, lbl)}</td>
        </tr>"""
    return f"""<table><thead><tr>
      <th>Project</th><th>Path</th><th>axios ver</th>
      <th>plain-crypto-js</th><th>Dropper Evidence</th><th>Related Pkgs</th><th>Found in</th><th>Status</th>
    </tr></thead><tbody>{out}</tbody></table>"""


def refs_html():
    links = ''.join(f'<a href="{url}" target="_blank">{name}</a>' for name, url in REFERENCES)
    return f'<div class="refs"><h3>References &amp; Advisories</h3>{links}</div>'


def build_html(compromised, has_axios, pkg_count, lock_count,
               rat_found, rat_hash_match, rat_running, c2_active, global_crypto, launch_persist,
               now, hostname):
    sys_bad = rat_found or rat_running or c2_active or bool(compromised) or global_crypto or launch_persist
    dc = 'd' if compromised else 'ok'
    wc = 'w' if has_axios else 'ok'
    ioc_cls = 'd' if (rat_found or rat_running or c2_active or launch_persist) else 'ok'

    ioc_html = (
        "<div class='ioc-banner'><div class='ioc-icon'>🚨</div>"
        "<div class='ioc-text'><h2>SYSTEM COMPROMISED — ACTIVE THREAT DETECTED</h2>"
        "<p>RAT binary, active C2 connection, or launch persistence found. Isolate immediately.</p></div></div>"
        if (rat_found or rat_running or c2_active or launch_persist) else
        "<div class='ioc-banner clear'><div class='ioc-icon'>✅</div>"
        "<div class='ioc-text clear'><h2>No Active System IOCs Detected</h2>"
        "<p>/Library/Caches/com.apple.act.mond not present, no active C2 connections, no launch persistence. "
        "Check compromised dep entries below.</p></div></div>"
    )

    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>Axios Supply-Chain Scanner</title>
<style>{CSS}</style></head><body>
<div class="hdr">
  <h1>⚠ AXIOS SUPPLY-CHAIN ATTACK — SECURITY SCAN REPORT</h1>
  <div class="sub">axios@1.14.1 / axios@0.30.4 compromised · plain-crypto-js@4.2.1 RAT dropper · 2026-03-31</div>
  <div class="ts">Scanned: {now} · Host: {hostname} · {pkg_count} package.json + {lock_count} lock files</div>
  <div class="{'sys-bad' if sys_bad else 'sys-ok'}">System Status: {'⚠ COMPROMISED' if sys_bad else '✅ CLEAN'}</div>
</div>
<div class="wrap">
  {ioc_html}
  <div class="grid">
    <div class="card {dc}"><div class="cl">Compromised Repos</div><div class="cv">{len(compromised)}</div></div>
    <div class="card {wc}"><div class="cl">Other Axios Repos</div><div class="cv">{len(has_axios)}</div></div>
    <div class="card i"><div class="cl">pkg.json Scanned</div><div class="cv">{pkg_count}</div></div>
    <div class="card i"><div class="cl">Lock Files</div><div class="cv">{lock_count}</div></div>
    <div class="card {ioc_cls}"><div class="cl">System IOC</div><div class="cv">{'FOUND' if (rat_found or rat_running or c2_active or launch_persist) else 'CLEAN'}</div></div>
    <div class="card {'d' if global_crypto else 'ok'}"><div class="cl">Global npm</div><div class="cv">{'HIT' if global_crypto else 'CLEAN'}</div></div>
  </div>
  <div class="ti">
    <h3>Threat Intelligence</h3>
    <div class="ir"><span class="il">Compromised axios versions</span><span class="iv">1.14.1, 0.30.4</span></div>
    <div class="ir"><span class="il">Malicious dependency</span><span class="iv">plain-crypto-js@4.2.1</span></div>
    <div class="ir"><span class="il">Related packages</span><span class="iv">@shadanai/openclaw · @qqbrowser/openclaw-qbot</span></div>
    <div class="ir"><span class="il">macOS RAT binary</span><span class="iv">/Library/Caches/com.apple.act.mond</span></div>
    <div class="ir"><span class="il">RAT SHA256 (macOS)</span><span class="iv" style="font-size:11px">{PACKAGE_HASHES['com.apple.act.mond'][:16]}…</span></div>
    <div class="ir"><span class="il">C2 server</span><span class="iv">{C2_DOMAIN}:{C2_PORT} · {C2_IP}</span></div>
    <div class="ir"><span class="il">Campaign path</span><span class="iv">{CAMPAIGN_PATH}</span></div>
    <div class="ir"><span class="il">Attack window</span><span class="iv">{ATTACK_WINDOW}</span></div>
    <div class="ir"><span class="il">Compromised account</span><span class="iv">{COMPROMISED_ACCOUNT} → {ATTACKER_ACCOUNT}</span></div>
    <div class="ir"><span class="il">RAT binary present</span><span class="iv">{'YES ⚠' if rat_found else 'No ✓'}</span></div>
    <div class="ir"><span class="il">RAT SHA256 verified</span><span class="iv">{'MATCH ⚠' if rat_hash_match else ('N/A — not found' if not rat_found else '⚠ Mismatch — unknown binary')}</span></div>
    <div class="ir"><span class="il">RAT process (pgrep)</span><span class="iv">{'YES ⚠' if rat_running else 'No ✓'}</span></div>
    <div class="ir"><span class="il">Active C2 (lsof -i)</span><span class="iv">{'YES ⚠' if c2_active else 'No ✓'}</span></div>
    <div class="ir"><span class="il">Launch persistence</span><span class="iv">{'FOUND ⚠' if launch_persist else 'No ✓'}</span></div>
    <div class="ir"><span class="il">plain-crypto-js global</span><span class="iv">{'YES ⚠' if global_crypto else 'No ✓'}</span></div>
    <div class="ir"><span class="il">GitHub Advisory</span><span class="iv"><a href="https://github.com/advisories/GHSA-fw8c-xr5c-95f9" target="_blank">GHSA-fw8c-xr5c-95f9</a></span></div>
    <div class="ir"><span class="il">OSV Advisory</span><span class="iv"><a href="https://osv.dev/vulnerability/MAL-2026-2306" target="_blank">MAL-2026-2306</a></span></div>
  </div>
  <div class="ti">
    <h3>Known Package SHA256 Hashes</h3>
    {''.join(f'<div class="ir"><span class="il">{k}</span><span class="iv" style="font-size:11px;word-break:break-all">{v}</span></div>' for k, v in PACKAGE_HASHES.items())}
    <h3 style="margin-top:14px">npm SHA1 Integrity</h3>
    {''.join(f'<div class="ir"><span class="il">{k}</span><span class="iv" style="font-size:11px">{v}</span></div>' for k, v in PACKAGE_SHA1.items())}
  </div>
  <div class="sec">
    <h2>🔴 Compromised / High-Risk Projects ({len(compromised)})</h2>
    {rows_html(compromised, "danger")}
  </div>
  <div class="sec">
    <h2>🟡 Projects with Other Axios Versions ({len(has_axios)})</h2>
    {rows_html(has_axios, "warning")}
  </div>
  <div class="rem">
    <h3>Remediation Steps</h3>
    <div class="step"><div class="sn">1</div><div><strong>Remove RAT binary</strong><code>sudo rm -f /Library/Caches/com.apple.act.mond</code></div></div>
    <div class="step"><div class="sn">2</div><div><strong>Kill RAT process</strong><code>pkill -f "/Library/Caches/com.apple.act.mond"</code></div></div>
    <div class="step"><div class="sn">3</div><div><strong>Remove malicious pkg (npm)</strong><code>npm uninstall plain-crypto-js &amp;&amp; npm install</code></div></div>
    <div class="step"><div class="sn">4</div><div><strong>Remove malicious pkg (yarn)</strong><code>yarn remove plain-crypto-js &amp;&amp; yarn install</code></div></div>
    <div class="step"><div class="sn">5</div><div><strong>Remove malicious pkg (pnpm)</strong><code>pnpm remove plain-crypto-js &amp;&amp; pnpm install</code></div></div>
    <div class="step"><div class="sn">6</div><div><strong>Pin to safe version + add overrides</strong><code>npm install axios@1.14.0 # add overrides/resolutions in package.json</code></div></div>
    <div class="step"><div class="sn">7</div><div><strong>Verify C2 gone</strong><code>lsof -i | grep -E "sfrclak|142.11.206.73"</code></div></div>
    <div class="step"><div class="sn">8</div><div><strong>Check launch persistence</strong><code>ls ~/Library/LaunchAgents/ /Library/LaunchAgents/ /Library/LaunchDaemons/</code></div></div>
    <div class="step"><div class="sn">9</div><div><strong>Use --ignore-scripts in CI/CD</strong><code>npm ci --ignore-scripts</code></div></div>
    <div class="step"><div class="sn">10</div><div><strong style="color:#ff4444">If compromised — rotate ALL secrets</strong><br>
      <span style="color:#999;font-size:13px">RAT supports runscript/peinject. Rotate API keys, npm tokens, SSH keys, AWS keys, CI/CD secrets, .env values. Rebuild from known-good state.</span>
    </div></div>
  </div>
  {refs_html()}
</div>
<div class="foot">
  security-axios scanner ·
  <a href="https://github.com/advisories/GHSA-fw8c-xr5c-95f9" target="_blank">GHSA-fw8c-xr5c-95f9</a> ·
  <a href="https://osv.dev/vulnerability/MAL-2026-2306" target="_blank">MAL-2026-2306</a> ·
  <a href="https://snyk.io/blog/axios-npm-package-compromised-supply-chain-attack-delivers-cross-platform/" target="_blank">Snyk</a> ·
  <a href="https://www.wiz.io/blog/axios-npm-compromised-in-supply-chain-attack" target="_blank">Wiz</a> ·
  <a href="https://www.stepsecurity.io/blog/axios-compromised-on-npm-malicious-versions-drop-remote-access-trojan" target="_blank">StepSecurity</a> ·
  <a href="https://www.aikido.dev/blog/axios-npm-compromised-maintainer-hijacked-rat" target="_blank">Aikido</a>
</div>
</body></html>"""
