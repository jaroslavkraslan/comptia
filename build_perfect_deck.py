#!/usr/bin/env python3
"""Builds the comprehensive single-document presentation combining Course Intro,
Montag (Theorie + Labs), Dienstag (Theorie + Labs), Mittwoch (Theorie + Labs + Troubleshooting + Quiz).
"""
import subprocess
import re

def get_git_file(path):
    return subprocess.check_output(["git", "show", f"HEAD:{path}"], encoding="utf-8")

def extract_slides(content):
    parts = re.split(r'<section\s+class="slide[^"]*"[^>]*>', content)
    slides = []
    for part in parts[1:]:
        end_idx = part.find('</section>')
        if end_idx != -1:
            slide_body = part[:end_idx].strip()
            slides.append(slide_body)
    return slides

t_raw = get_git_file("materials/linux-plus-xk0-005-praesentation-de.html")
l_raw = get_git_file("materials/linux-plus-labs-de.html")

t_slides = extract_slides(t_raw)
l_slides = extract_slides(l_raw)

# Definition of the curriculum in exact chronological order:
# Format: (Type, Index, DayTag, DayLabel, SlideTitle)
plan = [
    # ==================== INTRO ====================
    ("T", 0, "intro", "Intro", "CompTIA Linux+ XK0-005"),
    ("T", 3, "intro", "Zugang", "Zugang zu den Lab-Servern & Web-Tools"),
    ("T", 4, "intro", "Prüfung", "Prüfungsaufbau & Gewichtung (XK0-005)"),
    ("T", 1, "intro", "Stundenplan", "3-Tage-Gesamtstundenplan (09:00 – 17:00 Uhr)"),
    ("L", 0, "intro", "Lab Matrix", "12-Lab Übersicht & Schnellzugriff"),
    ("L", 2, "intro", "Lab Setup", "Lab-Umgebung & Test-Framework"),
    
    # ==================== MONTAG (TAG 1) ====================
    ("CUSTOM_TAG1_HEADER", 0, "tag1", "Montag", "Montag (Tag 1): Start & Tagesablauf (09:00 – 17:00 Uhr)"),
    ("T", 5, "tag1", "Montag", "Linux Boot-Prozess: Phasen & GRUB2 im Detail"),
    ("T", 6, "tag1", "Montag", "Dateisystemhierarchie (FHS) & Hardware-Erkennung"),
    ("T", 7, "tag1", "Montag", "Linux-Geräte, udev-Regeln & Kernel-Module"),
    ("T", 8, "tag1", "Montag", "Dateimanipulation, Streams, sed & awk"),
    ("L", 3, "tag1", "Montag", "Lab 01 (Teil 1): Dateisystem, FHS & Suche"),
    ("L", 4, "tag1", "Montag", "Lab 01 (Teil 2): Hardlinks, Symlinks & Filesystem-Status"),
    ("L", 5, "tag1", "Montag", "Lab 02 (Teil 1): Logdatei-Analyse mit awk, sort & uniq"),
    ("L", 6, "tag1", "Montag", "Lab 02 (Teil 2): In-Place sed, CSV-Berechnung & iconv"),
    ("T", 9, "tag1", "Montag", "Speicherverwaltung: Partitionierung, Dateisysteme & LVM"),
    ("T", 10, "tag1", "Montag", "Software-RAID (mdadm), LUKS & Swap-Management"),
    ("L", 7, "tag1", "Montag", "Lab 03 (Teil 1): tar Archive, Wiederherstellung & Integrität"),
    ("L", 8, "tag1", "Montag", "Lab 03 (Teil 2): rsync Sync, Dry-Run & Sparse-Dateien"),
    ("T", 11, "tag1", "Montag", "Netzwerkkonfiguration: iproute2, NetworkManager & Netplan"),
    ("T", 12, "tag1", "Montag", "Erweitertes Netzwerk: Bonding, Bridging, VLAN & DHCP"),
    ("L", 13, "tag1", "Montag", "Lab 06 (Teil 1): iproute2, Next-Hop Routing & DNS-Pipeline"),
    ("L", 14, "tag1", "Montag", "Lab 06 (Teil 2): Sockets mit ss & Schicht-für-Schicht Diagnose"),
    ("T", 13, "tag1", "Montag", "Lokalisierung, Zeitzonen & NTP-Zeitsynchronisation"),
    ("T", 14, "tag1", "Montag", "Cloud, Virtualisierung (KVM/libvirt) & cloud-init"),
    ("T", 15, "tag1", "Montag", "Serverrollen: Web, DNS, Storage, Directory & Mail"),
    ("T", 16, "tag1", "Montag", "Grafische Oberflächen: X11 vs. Wayland & Remote GUI"),
    
    # ==================== DIENSTAG (TAG 2) ====================
    ("CUSTOM_TAG2_HEADER", 0, "tag2", "Dienstag", "Dienstag (Tag 2): Start & Tagesablauf (09:00 – 17:00 Uhr)"),
    ("T", 19, "tag2", "Dienstag", "Benutzer- & Gruppenverwaltung, Shadow-Passwörter & Aging"),
    ("T", 22, "tag2", "Dienstag", "Rechte, POSIX ACLs, SELinux & AppArmor"),
    ("L", 9, "tag2", "Dienstag", "Lab 04 (Teil 1): Dateirechte, umask, Traversierung & Sticky Bit"),
    ("L", 10, "tag2", "Dienstag", "Lab 04 (Teil 2): POSIX ACLs, SUID/SGID & Security-Kontexte"),
    ("T", 18, "tag2", "Dienstag", "Sicherheitskonzepte, PKI, TLS & System-Hardening"),
    ("T", 21, "tag2", "Dienstag", "Fernzugriff: SSH Hardening, Tunnel & sudo-Privilegien"),
    ("L", 21, "tag2", "Dienstag", "Lab 10 (Teil 1): Benutzeridentität, Accounts & Aging"),
    ("L", 22, "tag2", "Dienstag", "Lab 10 (Teil 2): Ed25519 SSH-Keys, Agent & Config"),
    ("T", 20, "tag2", "Dienstag", "Linux Firewalls: firewalld, UFW, iptables & nftables"),
    ("T", 17, "tag2", "Dienstag", "Software- & Paketmanagement: DNF, APT, Zypper & Sandboxing"),
    ("L", 25, "tag2", "Dienstag", "Lab 12 (Teil 1): Paketverwaltung (APT vs. DNF/RPM) & Journald"),
    ("L", 26, "tag2", "Dienstag", "Lab 12 (Teil 2): Lokalisierung, Zeitzonen & Podman"),
    ("T", 23, "tag2", "Dienstag", "Logging-Dienste: journald, rsyslog, logrotate & auditd"),
    ("L", 11, "tag2", "Dienstag", "Lab 05 (Teil 1): Prozessanalyse, Hierarchien & Job Control"),
    ("L", 12, "tag2", "Dienstag", "Lab 05 (Teil 2): Linux-Signale, trap & Aufgabenplanung (cron)"),
    ("L", 15, "tag2", "Dienstag", "Lab 07 (Teil 1): systemd Services, Status & Self-Healing"),
    ("L", 16, "tag2", "Dienstag", "Lab 07 (Teil 2): systemd Timer-Units & Journal-Logging"),
    
    # ==================== MITTWOCH (TAG 3) ====================
    ("CUSTOM_TAG3_HEADER", 0, "tag3", "Mittwoch", "Mittwoch (Tag 3): Start & Tagesablauf (09:00 – 17:00 Uhr)"),
    ("T", 24, "tag3", "Mittwoch", "Bash-Scripting: Best Practices, Syntax & Error-Handling"),
    ("L", 17, "tag3", "Mittwoch", "Lab 08 (Teil 1): Bash-Scripting, Exit-Codes & Conditionals"),
    ("L", 18, "tag3", "Mittwoch", "Lab 08 (Teil 2): Signal-Traps & Backup-Rotation"),
    ("T", 26, "tag3", "Mittwoch", "Versionskontrolle mit Git: Branching, Merge & Rebase"),
    ("L", 19, "tag3", "Mittwoch", "Lab 09 (Teil 1): Git Repository, Commits & Branches"),
    ("L", 20, "tag3", "Mittwoch", "Lab 09 (Teil 2): Merge-Konflikte lösen & Bare Remotes"),
    ("T", 25, "tag3", "Mittwoch", "Containerisierung: Podman, Docker & Containerfiles"),
    ("T", 27, "tag3", "Mittwoch", "Infrastructure as Code: Ansible, Terraform & CI/CD"),
    ("T", 28, "tag3", "Mittwoch", "Container-Orchestrierung: Kubernetes & Docker Compose"),
    ("T", 29, "tag3", "Mittwoch", "Troubleshooting: Speicher, I/O Engpässe & Dateisystemfehler"),
    ("T", 30, "tag3", "Mittwoch", "Troubleshooting: Systematische Netzwerk-Fehleranalyse (L1–L7)"),
    ("T", 31, "tag3", "Mittwoch", "Troubleshooting: CPU, Arbeitsspeicher & OOM-Killer"),
    ("T", 32, "tag3", "Mittwoch", "Troubleshooting: Login-Probleme & Dateiberechtigungen"),
    ("T", 33, "tag3", "Mittwoch", "Troubleshooting: systemd Service-Diagnose & Unit-Design"),
    ("T", 34, "tag3", "Mittwoch", "Troubleshooting: Boot-Probleme & Notfall-Wiederherstellung"),
    ("L", 23, "tag3", "Mittwoch", "Lab 11: 7 Reale Fehler-Szenarien (Szenarien 1–3)"),
    ("L", 24, "tag3", "Mittwoch", "Lab 11: 7 Reale Fehler-Szenarien (Szenarien 4–7)"),
    ("L", 27, "tag3", "Mittwoch", "Test-Suite & Validierungs-Matrix (34 Checks)"),
    ("T", 35, "tag3", "Mittwoch", "Die 12 Praxis-Labs & PBQ-Prüfungsstrategien"),
    ("T", 36, "tag3", "Mittwoch", "Abschlusstest (Quiz), PROTRANET Feedback & Kursabschluss")
]

# Slide indices (0-based) for jump buttons
lab_jump_indices = {
    "Lab 01": 11,   # Slide 12
    "Lab 02": 13,   # Slide 14
    "Lab 03": 17,   # Slide 18
    "Lab 04": 30,   # Slide 31
    "Lab 05": 41,   # Slide 42
    "Lab 06": 21,   # Slide 22
    "Lab 07": 43,   # Slide 44
    "Lab 08": 47,   # Slide 48
    "Lab 09": 50,   # Slide 51
    "Lab 10": 34,   # Slide 35
    "Lab 11": 61,   # Slide 62
    "Lab 12": 38,   # Slide 39
}

custom_matrix_html = f"""<p class="eyebrow">Praxis-Labor · Schnellübersicht</p>
  <h1>Linux+ <span class="accent">Laborübungen</span> (Labs 01–12)</h1>
  <p class="lead">12 strukturierte Praxis-Workshops: Step-by-Step Aufgaben, Testbefehle, Erklärungen und automatische Validierung für Ubuntu (Debian) & AlmaLinux (RHEL).</p>
  
  <div class="grid four" style="margin-top:10px">
    <div class="card">
      <span class="badge cmd">Lab 01</span> <span class="accent">Dateisystem & FHS</span>
      <p class="subtle" style="font-size:.78rem;margin:4px 0">Navigation, Inodes, Hardlinks/Symlinks, find, du/df.</p>
      <button class="lab-btn" onclick="jumpTo({lab_jump_indices['Lab 01']})">Starten →</button>
    </div>
    <div class="card">
      <span class="badge cmd">Lab 02</span> <span class="accent">Text & Pipes</span>
      <p class="subtle" style="font-size:.78rem;margin:4px 0">grep, awk, sed, sort, uniq, iconv, CSV & Streams.</p>
      <button class="lab-btn" onclick="jumpTo({lab_jump_indices['Lab 02']})">Starten →</button>
    </div>
    <div class="card">
      <span class="badge cmd">Lab 03</span> <span class="accent">Archiv & Backup</span>
      <p class="subtle" style="font-size:.78rem;margin:4px 0">tar, gzip/bz2/xz, sha256, rsync incremental, sparse files.</p>
      <button class="lab-btn" onclick="jumpTo({lab_jump_indices['Lab 03']})">Starten →</button>
    </div>
    <div class="card">
      <span class="badge cmd">Lab 04</span> <span class="accent">Rechte & ACL</span>
      <p class="subtle" style="font-size:.78rem;margin:4px 0">chmod, umask, Sticky Bit, POSIX ACLs, SUID/SGID, SELinux.</p>
      <button class="lab-btn" onclick="jumpTo({lab_jump_indices['Lab 04']})">Starten →</button>
    </div>

    <div class="card">
      <span class="badge cmd">Lab 05</span> <span class="green">Prozesse & Jobs</span>
      <p class="subtle" style="font-size:.78rem;margin:4px 0">ps, top, Job-Control (&, bg, fg), Signale, nice/renice, cron.</p>
      <button class="lab-btn" onclick="jumpTo({lab_jump_indices['Lab 05']})">Starten →</button>
    </div>
    <div class="card">
      <span class="badge cmd">Lab 06</span> <span class="green">Netzwerk & DNS</span>
      <p class="subtle" style="font-size:.78rem;margin:4px 0">iproute2, Routing, DNS (dig, nsswitch), ss Sockets.</p>
      <button class="lab-btn" onclick="jumpTo({lab_jump_indices['Lab 06']})">Starten →</button>
    </div>
    <div class="card">
      <span class="badge cmd">Lab 07</span> <span class="green">systemd & Timer</span>
      <p class="subtle" style="font-size:.78rem;margin:4px 0">Service-Units, Self-Healing Restarts, Timer-Units, journalctl.</p>
      <button class="lab-btn" onclick="jumpTo({lab_jump_indices['Lab 07']})">Starten →</button>
    </div>
    <div class="card">
      <span class="badge cmd">Lab 08</span> <span class="green">Bash-Skripting</span>
      <p class="subtle" style="font-size:.78rem;margin:4px 0">Exit-Codes, set -euo pipefail, Schleifen, Traps, Retention.</p>
      <button class="lab-btn" onclick="jumpTo({lab_jump_indices['Lab 08']})">Starten →</button>
    </div>

    <div class="card">
      <span class="badge cmd">Lab 09</span> <span class="purple">Git Versionskontrolle</span>
      <p class="subtle" style="font-size:.78rem;margin:4px 0">Branches, Commits, Merge-Konflikte, Bare-Remotes, Clone.</p>
      <button class="lab-btn" onclick="jumpTo({lab_jump_indices['Lab 09']})">Starten →</button>
    </div>
    <div class="card">
      <span class="badge cmd">Lab 10</span> <span class="purple">SSH & Accounts</span>
      <p class="subtle" style="font-size:.78rem;margin:4px 0">Ed25519 Keys, ssh-agent, ~/.ssh/config, Passwd & Aging.</p>
      <button class="lab-btn" onclick="jumpTo({lab_jump_indices['Lab 10']})">Starten →</button>
    </div>
    <div class="card">
      <span class="badge cmd">Lab 11</span> <span class="amber">Troubleshooting</span>
      <p class="subtle" style="font-size:.78rem;margin:4px 0">7 reale Szenarien (Rechte, CRLF, lsof +L1, Locales, CPU).</p>
      <button class="lab-btn" onclick="jumpTo({lab_jump_indices['Lab 11']})">Starten →</button>
    </div>
    <div class="card">
      <span class="badge cmd">Lab 12</span> <span class="amber">Software & DNF/APT</span>
      <p class="subtle" style="font-size:.78rem;margin:4px 0">Paketverwaltung, RPM/DPKG Abfragen, journald, Podman.</p>
      <button class="lab-btn" onclick="jumpTo({lab_jump_indices['Lab 12']})">Starten →</button>
    </div>
  </div>"""

custom_tag1_html = """<p class="eyebrow">Tagesstruktur · Tag 1 (Montag 07.12.2026)</p>
  <h2>Montag (Tag 1): Start & Tagesablauf (09:00 – 17:00 Uhr)</h2>
  <div class="grid two">
    <div class="card">
      <h3>🌅 Vormittag (09:00 – 12:30 Uhr)</h3>
      <p><b>09:00 – 10:30 Uhr · Block 1 (Theorie)</b></p>
      <ul>
        <li>Begrüßung, Kursübersicht & Labor-Einrichtung (Guacamole / SSH)</li>
        <li>Linux Boot-Prozess: UEFI/BIOS $\to$ GRUB2 $\to$ Kernel $\to$ initramfs $\to$ systemd</li>
        <li>Dateisystemhierarchie (FHS 3.0), Inodes, Hardware & udev-Regeln</li>
        <li>Dateimanipulation, Streams, Redirections, sed & awk</li>
      </ul>
      <div class="tip"><b>10:30 – 10:45 Uhr:</b> ☕ Kaffeepause (15 Min.)</div>
      <p style="margin-top:8px"><b>10:45 – 12:30 Uhr · Block 2 (Praxis-Labs)</b></p>
      <ul>
        <li><span class="badge lab">Lab 01</span> Dateisystem, FHS, Navigation & Links</li>
        <li><span class="badge lab">Lab 02</span> Textverarbeitung, Streams, awk, sed & Logs</li>
      </ul>
      <div class="tip green"><b>12:30 – 13:30 Uhr:</b> 🍽️ Mittagspause (60 Min.)</div>
    </div>
    <div class="card highlight">
      <h3>🌆 Nachmittag (13:30 – 17:00 Uhr)</h3>
      <p><b>13:30 – 15:00 Uhr · Block 3 (Theorie & Labs)</b></p>
      <ul>
        <li>Speicherverwaltung, Partitionierung (GPT/MBR), Dateisysteme & LVM</li>
        <li>Software-RAID (mdadm), LUKS-Verschlüsselung & Swap</li>
        <li><span class="badge lab">Lab 03</span> Archivieren, Backup, tar & rsync</li>
      </ul>
      <div class="tip"><b>15:00 – 15:15 Uhr:</b> ☕ Kaffeepause (15 Min.)</div>
      <p style="margin-top:8px"><b>15:15 – 17:00 Uhr · Block 4 (Theorie & Labs)</b></p>
      <ul>
        <li>Netzwerkkonfiguration: iproute2, NetworkManager, Netplan & DNS</li>
        <li>Erweitertes Netzwerk: Bonding, Bridging, VLAN & DHCP</li>
        <li><span class="badge lab">Lab 06</span> Netzwerk-Sockets, Routing & DNS-Pipeline</li>
        <li>Tag 1 Review & Q&A</li>
      </ul>
    </div>
  </div>"""

custom_tag2_html = """<p class="eyebrow">Tagesstruktur · Tag 2 (Dienstag 08.12.2026)</p>
  <h2>Dienstag (Tag 2): Start & Tagesablauf (09:00 – 17:00 Uhr)</h2>
  <div class="grid two">
    <div class="card">
      <h3>🌅 Vormittag (09:00 – 12:30 Uhr)</h3>
      <p><b>09:00 – 10:30 Uhr · Block 1 (Theorie)</b></p>
      <ul>
        <li>Benutzer- & Gruppenverwaltung (<code>/etc/passwd</code>, <code>/etc/shadow</code>, <code>chage</code>)</li>
        <li>Standardberechtigungen (rwx, umask 022/027, Traversierung)</li>
        <li>Spezial-Bits: SUID (4xxx), SGID (2xxx), Sticky Bit (1xxx)</li>
        <li>POSIX ACLs (<code>getfacl</code>, <code>setfacl</code>) & SELinux / AppArmor</li>
      </ul>
      <div class="tip"><b>10:30 – 10:45 Uhr:</b> ☕ Kaffeepause (15 Min.)</div>
      <p style="margin-top:8px"><b>10:45 – 12:30 Uhr · Block 2 (Praxis-Labs)</b></p>
      <ul>
        <li><span class="badge lab">Lab 04</span> Dateiberechtigungen, umask, POSIX ACLs & SUID</li>
        <li>Sicherheitskonzepte, PKI, TLS Zertifikate & OpenSSH Hardening</li>
      </ul>
      <div class="tip green"><b>12:30 – 13:30 Uhr:</b> 🍽️ Mittagspause (60 Min.)</div>
    </div>
    <div class="card highlight">
      <h3>🌆 Nachmittag (13:30 – 17:00 Uhr)</h3>
      <p><b>13:30 – 15:00 Uhr · Block 3 (Praxis & Theorie)</b></p>
      <ul>
        <li><span class="badge lab">Lab 10</span> Benutzeridentität, SSH Hardening & Ed25519 Keys</li>
        <li>Linux Firewalls: firewalld, UFW, nftables & iptables</li>
        <li>Software- & Paketmanagement (APT vs. DNF vs. RPM vs. Zypper)</li>
        <li><span class="badge lab">Lab 12</span> Paketverwaltung, Journald & Lokalisierung</li>
      </ul>
      <div class="tip"><b>15:00 – 15:15 Uhr:</b> ☕ Kaffeepause (15 Min.)</div>
      <p style="margin-top:8px"><b>15:15 – 17:00 Uhr · Block 4 (Labs & Review)</b></p>
      <ul>
        <li>Logging-Dienste: journald, rsyslog, logrotate & auditd</li>
        <li><span class="badge lab">Lab 05</span> Prozessanalyse, Signale & cron</li>
        <li><span class="badge lab">Lab 07</span> systemd Services, Self-Healing & Timers</li>
        <li>Tag 2 Q&A & Praxistipps</li>
      </ul>
    </div>
  </div>"""

custom_tag3_html = """<p class="eyebrow">Tagesstruktur · Tag 3 (Mittwoch 09.12.2026)</p>
  <h2>Mittwoch (Tag 3): Start & Tagesablauf (09:00 – 17:00 Uhr)</h2>
  <div class="grid two">
    <div class="card">
      <h3>🌅 Vormittag (09:00 – 12:30 Uhr)</h3>
      <p><b>09:00 – 10:30 Uhr · Block 1 (Scripting & Git)</b></p>
      <ul>
        <li>Bash-Scripting Best Practices (<code>set -euo pipefail</code>, Traps, Loops)</li>
        <li><span class="badge lab">Lab 08</span> Bash-Scripting, Exit-Codes & Backup-Rotation</li>
        <li>Versionskontrolle mit Git (Branches, 3-Way Merge, Konfliktbehebung)</li>
        <li><span class="badge lab">Lab 09</span> Git Workflows & Merge-Konflikte lösen</li>
      </ul>
      <div class="tip"><b>10:30 – 10:45 Uhr:</b> ☕ Kaffeepause (15 Min.)</div>
      <p style="margin-top:8px"><b>10:45 – 12:30 Uhr · Block 2 (Containers & Automation)</b></p>
      <ul>
        <li>Containerisierung mit Podman & Docker (Containerfiles, Rootless)</li>
        <li>Infrastructure as Code (Ansible Playbooks, Terraform, Kubernetes)</li>
        <li>Systematisches CompTIA 6-Stufen-Troubleshooting Modell</li>
      </ul>
      <div class="tip green"><b>12:30 – 13:30 Uhr:</b> 🍽️ Mittagspause (60 Min.)</div>
    </div>
    <div class="card amber-highlight">
      <h3>🌆 Nachmittag (13:30 – 17:00 Uhr)</h3>
      <p><b>13:30 – 15:00 Uhr · Block 3 (Mega Break-Fix)</b></p>
      <ul>
        <li><span class="badge lab">Lab 11</span> <b>Großes Troubleshooting: 7 Reale Fehler-Szenarien</b></li>
        <li>Szenarien 1–3: Boot/fstab, Inodes/Disk voll, Service Port-Konflikt</li>
        <li>Szenarien 4–7: Netzwerk/DNS, SSH/SELinux, Zombies, Broken Cron</li>
        <li><span class="badge test">Validierung</span> Gesamte Testsuite (34 Checks) ausführen</li>
      </ul>
      <div class="tip"><b>15:00 – 15:15 Uhr:</b> ☕ Kaffeepause (15 Min.)</div>
      <p style="margin-top:8px"><b>15:15 – 17:00 Uhr · Block 4 (PBQs, Quiz & Abschluss)</b></p>
      <ul>
        <li>CompTIA Performance-Based Questions (PBQ) Strategien</li>
        <li><b>Interaktiver CompTIA Linux+ Abschlusstest (Quiz)</b></li>
        <li>Gemeinsame Review aller Prüfungsfragen & Besprechung</li>
        <li><b>PROTRANET Kursbeurteilung (Feedback-Bogen)</b> & Verabschiedung</li>
      </ul>
    </div>
  </div>"""

def clean_body(body, tag_day, is_lab):
    body = re.sub(r'<div class="top-bar">.*?</div>\s*', '', body, flags=re.DOTALL)
    # clean extra stray tags if any
    body = re.sub(r'^\s*</div>\s*', '', body)
    return body

assembled_slides = []

for idx, (stype, sidx, tag_day, short_label, full_title) in enumerate(plan):
    if stype == "CUSTOM_TAG1_HEADER":
        body = custom_tag1_html
        is_lab = False
    elif stype == "CUSTOM_TAG2_HEADER":
        body = custom_tag2_html
        is_lab = False
    elif stype == "CUSTOM_TAG3_HEADER":
        body = custom_tag3_html
        is_lab = False
    elif stype == "L" and sidx == 0:
        body = custom_matrix_html
        is_lab = True
    elif stype == "T":
        body = t_slides[sidx]
        is_lab = False
    else:
        body = l_slides[sidx]
        is_lab = True
        
    cleaned_body = clean_body(body, tag_day, is_lab)
    
    # Format top-bar
    eyebrow_text = f"CompTIA Linux+ XK0-005 · {'Praxis-Labor' if is_lab else 'Theorie & Praxis'}"
    if tag_day == "tag1":
        eyebrow_text += " · Tag 1 (Montag 07.12.2026)"
    elif tag_day == "tag2":
        eyebrow_text += " · Tag 2 (Dienstag 08.12.2026)"
    elif tag_day == "tag3":
        eyebrow_text += " · Tag 3 (Mittwoch 09.12.2026)"
    else:
        eyebrow_text += " · Kursübersicht & Setup"
        
    top_bar = f"""  <div class="top-bar">
    <p class="eyebrow">{eyebrow_text}</p>
    <div class="hub-links">
      <a class="hub-link term" href="/guacamole/" target="_blank">🖥️ Lab-Terminal</a>
      <a class="hub-link quiz" href="/quiz/" target="_blank">❓ Prüfungsquiz</a>
      <a class="hub-link" href="/feedback/" target="_blank">📝 Kursbeurteilung</a>
    </div>
  </div>\n"""
    
    if idx == 0:
        full_slide = f'<section class="slide active" data-day="{tag_day}" data-type="{"lab" if is_lab else "theory"}" data-title="{full_title}">\n{cleaned_body}\n</section>'
    else:
        full_slide = f'<section class="slide" data-day="{tag_day}" data-type="{"lab" if is_lab else "theory"}" data-title="{full_title}">\n{top_bar}{cleaned_body}\n</section>'
        
    assembled_slides.append((tag_day, is_lab, full_title, full_slide))

print(f"Total assembled slides: {len(assembled_slides)}")

html_header = """<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CompTIA Linux+ XK0-005 | 3-Tage Meisterkurs & Praxis-Labor</title>
<style>
  :root {
    color-scheme: dark;
    --bg: #07111f; --panel: #101f32; --panel-2: #142740;
    --text: #f3f7fc; --muted: #a9bad0;
    --cyan: #51d6e8; --blue: #79aaff; --green: #6de0ae; --amber: #ffca72; --red: #ff8e91; --purple: #b39ddb;
  }
  * { box-sizing: border-box; }
  html, body { width: 100%; height: 100%; margin: 0; }
  body { background: var(--bg); color: var(--text); font: 15px/1.45 system-ui, -apple-system, "Segoe UI", sans-serif; overflow: hidden; }
  .deck { height: 100%; position: relative; }
  .slide {
    display: none; position: absolute; inset: 0;
    padding: clamp(16px, 3.2vw, 40px) clamp(16px, 4.5vw, 70px) 76px;
    overflow-y: auto;
    background: radial-gradient(ellipse at 88% 8%, #17385280, transparent 38%), linear-gradient(140deg, #07111f 5%, #0a1727 72%, #0d2032);
  }
  .slide.active { display: flex; flex-direction: column; justify-content: flex-start; }
  .slide::after { content: ""; position: absolute; height: 4px; left: 0; right: 0; bottom: 0; background: linear-gradient(90deg, var(--cyan), var(--blue), var(--green), transparent 85%); opacity: .85; }
  
  .top-bar { display: flex; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 12px; flex-wrap: wrap; }
  .eyebrow { color: var(--cyan); text-transform: uppercase; letter-spacing: .16em; font-size: .78rem; font-weight: 750; margin: 0; }

  .hub-links { display: flex; gap: 6px; }
  .hub-link { color: var(--muted); text-decoration: none; font-size: .76rem; padding: 3px 8px; border-radius: 6px; border: 1px solid #ffffff18; background: #14274070; transition: .15s; font-weight: 600; }
  .hub-link:hover, .hub-link.active { color: #fff; border-color: var(--cyan); background: #1f375b; }
  .hub-link.quiz { border-color: #ffca7260; color: var(--amber); }
  .hub-link.quiz:hover { background: #3b2c12; color: #fff; }
  .hub-link.term { border-color: #6de0ae60; color: var(--green); }
  .hub-link.term:hover { background: #0e3328; color: #fff; }

  h1, h2, h3, p { margin-top: 0; }
  h1 { font-size: clamp(2.0rem, 4.2vw, 3.8rem); line-height: 1.08; letter-spacing: -.035em; max-width: 980px; margin-bottom: 14px; }
  h2 { font-size: clamp(1.4rem, 2.5vw, 2.1rem); line-height: 1.15; letter-spacing: -.025em; margin-bottom: 14px; }
  h3 { font-size: 0.95rem; margin-bottom: 6px; color: var(--blue); }
  .lead { color: var(--muted); font-size: clamp(0.92rem, 1.25vw, 1.1rem); max-width: 880px; margin-bottom: 16px; }
  .subtle { color: var(--muted); }
  .accent { color: var(--cyan); } .green { color: var(--green); } .amber { color: var(--amber); } .red { color: var(--red); } .purple { color: var(--purple); }

  .tag { display: inline-flex; border: 1px solid #51d6e850; color: var(--cyan); border-radius: 999px; padding: 3px 9px; font-size: .78rem; margin: 4px 6px 0 0; background: #102a3b80; }
  .tag.blue { border-color: #79aaff50; color: var(--blue); background: #14274080; }
  .tag.green { border-color: #6de0ae50; color: var(--green); background: #0e332880; }
  .tag.amber { border-color: #ffca7250; color: var(--amber); background: #3b2c1280; }
  .tag.purple { border-color: #b39ddb50; color: var(--purple); background: #2d1f4d80; }

  .grid { display: grid; gap: 12px; }
  .two { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .three { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .four { grid-template-columns: repeat(4, minmax(0, 1fr)); }
  
  .card { background: linear-gradient(145deg, #142740e8, #0d1b2ce8); border: 1px solid #ffffff16; border-radius: 12px; padding: 12px 14px; min-width: 0; }
  .card.highlight { border-color: #51d6e860; box-shadow: 0 0 16px #51d6e815; }
  .card.green-highlight { border-color: #6de0ae60; box-shadow: 0 0 16px #6de0ae15; }
  .card.amber-highlight { border-color: #ffca7260; box-shadow: 0 0 16px #ffca7215; }
  .card.purple-highlight { border-color: #b39ddb60; box-shadow: 0 0 16px #b39ddb15; }
  .card p:last-child, .card ul:last-child, .card pre:last-child { margin-bottom: 0; }

  ul { padding-left: 1.15em; margin: 0; }
  li { margin: .22em 0; }

  .code-box { position: relative; margin: 0 0 8px; }
  pre { background: #050c16; border: 1px solid #ffffff14; border-radius: 8px; padding: 8px 10px; margin: 0 0 6px; overflow-x: auto; font: .8rem/1.42 ui-monospace, "SF Mono", Menlo, Consolas, monospace; color: #d6e6f5; }
  .copy-btn { position: absolute; top: 6px; right: 6px; background: #1f375b; border: 1px solid #ffffff25; color: #a9bad0; border-radius: 4px; font-size: .7rem; padding: 2px 7px; cursor: pointer; transition: .15s; z-index: 2; }
  .copy-btn:hover { color: #07111f; background: var(--cyan); border-color: var(--cyan); }
  code { font: .88em ui-monospace, Menlo, Consolas, monospace; color: var(--green); }

  table { border-collapse: collapse; width: 100%; font-size: .82rem; margin-bottom: 6px; }
  th, td { border-bottom: 1px solid #ffffff18; padding: 4px 7px; text-align: left; vertical-align: top; }
  th { color: var(--cyan); font-weight: 650; }

  .tip { border-left: 3px solid var(--amber); padding: 6px 10px; margin-top: 6px; color: var(--muted); font-size: .84rem; background: #ffca7210; border-radius: 0 6px 6px 0; }
  .tip b { color: var(--amber); }
  .tip.green { border-color: var(--green); background: #6de0ae10; }
  .tip.green b { color: var(--green); }
  .tip.blue { border-color: var(--blue); background: #79aaff10; }
  .tip.blue b { color: var(--blue); }
  .tip.purple { border-color: var(--purple); background: #b39ddb10; }
  .tip.purple b { color: var(--purple); }

  .badge { display: inline-block; padding: 2px 6px; border-radius: 4px; font-size: .73rem; font-weight: 700; background: #1f375b; color: #a9bad0; margin-right: 4px; }
  .badge.rhel { background: #96281b40; color: #ff8e91; border: 1px solid #ff8e9150; }
  .badge.deb { background: #6b286b40; color: #d896ff; border: 1px solid #d896ff50; }
  .badge.cmd { background: #10382e; color: #6de0ae; border: 1px solid #6de0ae50; }
  .badge.test { background: #3b2c12; color: #ffca72; border: 1px solid #ffca7250; }
  .badge.lab { background: #102a3b; color: var(--cyan); border: 1px solid #51d6e850; }
  .badge.day { background: #2d1f4d; color: var(--purple); border: 1px solid #b39ddb50; }

  .lab-btn { display: inline-flex; align-items: center; justify-content: center; gap: 6px; background: #102a3b; border: 1px solid #51d6e860; color: var(--cyan); padding: 5px 10px; border-radius: 6px; font-size: .8rem; font-weight: 600; text-decoration: none; cursor: pointer; transition: .15s; margin-top: 4px; }
  .lab-btn:hover { background: var(--cyan); color: #07111f; }

  nav { position: fixed; left: 0; right: 0; bottom: 0; z-index: 100; display: flex; align-items: center; gap: 8px; padding: 8px 16px; background: #07111fe6; border-top: 1px solid #ffffff14; font-size: .82rem; color: var(--muted); backdrop-filter: blur(8px); flex-wrap: wrap; }
  nav button, nav select { background: var(--panel-2); color: var(--text); border: 1px solid #ffffff22; border-radius: 6px; padding: 5px 10px; font: inherit; cursor: pointer; }
  nav button:hover, nav select:hover { border-color: var(--cyan); }
  nav select { max-width: 380px; text-overflow: ellipsis; font-size: .8rem; }
  nav .nav-group { display: flex; align-items: center; gap: 6px; }
  nav .count { margin-left: auto; font-family: monospace; font-size: .88rem; color: var(--cyan); font-weight: 700; }

  .filter-pills { display: flex; gap: 4px; align-items: center; margin-right: 8px; }
  .pill { background: #101f32; border: 1px solid #ffffff16; color: var(--muted); padding: 3px 8px; border-radius: 4px; font-size: .74rem; cursor: pointer; transition: .12s; }
  .pill:hover, .pill.active { background: #1f375b; color: var(--cyan); border-color: var(--cyan); }

  @media (max-width: 900px) { .two, .three, .four { grid-template-columns: 1fr; } body { overflow: auto; } }
  @media print {
    body { overflow: visible; height: auto; background: #fff; color: #000; }
    .deck { height: auto; }
    .slide { display: block !important; position: static; page-break-after: always; background: #fff; padding: 16px; }
    .slide::after, nav, .copy-btn, .top-bar { display: none; }
    .card, pre { background: #f6f8fa; border-color: #d0d7de; color: #000; }
    h3, .eyebrow, th { color: #0969da; }
    code { color: #1a7f37; }
  }
</style>
</head>
<body>
<main class="deck" id="deck">
"""

slides_html = "\n\n".join(s[3] for s in assembled_slides)

html_footer = """
</main>

<nav>
  <div class="filter-pills">
    <button class="pill active" onclick="filterSlides('all')">Alle (66)</button>
    <button class="pill" onclick="filterSlides('tag1')">Tag 1: Mo (21)</button>
    <button class="pill" onclick="filterSlides('tag2')">Tag 2: Di (18)</button>
    <button class="pill" onclick="filterSlides('tag3')">Tag 3: Mi (21)</button>
    <button class="pill" onclick="filterSlides('lab')">🧪 Labs (12)</button>
    <button class="pill" onclick="filterSlides('troubleshoot')">🔍 Troubleshooting</button>
  </div>
  <div class="nav-group">
    <button onclick="prevSlide()" title="Vorherige Folie (←)">← Zurück</button>
    <button onclick="nextSlide()" title="Nächste Folie (→ / Leertaste)">Weiter →</button>
    <select id="slideSelect" onchange="showSlide(parseInt(this.value, 10))"></select>
    <button onclick="toggleFullscreen()" title="Vollbild umschalten (F)">⛶</button>
  </div>
  <span class="count"><span id="currIdx">1</span> / <span id="totalCount">66</span></span>
</nav>

<script>
  const slides = Array.from(document.querySelectorAll('.slide'));
  const select = document.getElementById('slideSelect');
  const currIdx = document.getElementById('currIdx');
  const totalCount = document.getElementById('totalCount');
  let current = 0;
  let activeFilter = 'all';

  totalCount.textContent = slides.length;

  function buildSelect() {
    select.innerHTML = '';
    slides.forEach((s, idx) => {
      const day = s.getAttribute('data-day') || '';
      const isLab = s.getAttribute('data-type') === 'lab';
      const title = s.getAttribute('data-title') || ('Folie ' + (idx + 1));
      
      let prefix = '';
      if (day === 'tag1') prefix = '[Tag 1: Mo] ';
      else if (day === 'tag2') prefix = '[Tag 2: Di] ';
      else if (day === 'tag3') prefix = '[Tag 3: Mi] ';
      else prefix = '[Intro] ';
      
      if (isLab) prefix += '🧪 ';
      
      const opt = document.createElement('option');
      opt.value = idx;
      opt.textContent = (idx + 1) + '. ' + prefix + title;
      select.appendChild(opt);
    });
  }

  buildSelect();

  function showSlide(index) {
    if (index < 0) index = 0;
    if (index >= slides.length) index = slides.length - 1;
    slides[current].classList.remove('active');
    current = index;
    slides[current].classList.add('active');
    currIdx.textContent = current + 1;
    select.value = current;
    try { history.replaceState(null, '', '#' + (current + 1)); } catch (e) {}
  }

  function nextSlide() {
    if (activeFilter === 'all') {
      showSlide(current + 1);
    } else {
      let next = current + 1;
      while (next < slides.length) {
        if (matchesFilter(slides[next], activeFilter)) {
          showSlide(next);
          return;
        }
        next++;
      }
    }
  }

  function prevSlide() {
    if (activeFilter === 'all') {
      showSlide(current - 1);
    } else {
      let prev = current - 1;
      while (prev >= 0) {
        if (matchesFilter(slides[prev], activeFilter)) {
          showSlide(prev);
          return;
        }
        prev--;
      }
    }
  }

  function jumpTo(idx) { showSlide(idx); }

  function matchesFilter(slide, filter) {
    if (filter === 'all') return true;
    if (filter === 'lab') return slide.getAttribute('data-type') === 'lab';
    if (filter === 'troubleshoot') return (slide.getAttribute('data-title') || '').toLowerCase().includes('troubleshoot') || (slide.getAttribute('data-title') || '').toLowerCase().includes('lab 11');
    return slide.getAttribute('data-day') === filter;
  }

  function filterSlides(filter) {
    activeFilter = filter;
    document.querySelectorAll('.filter-pills .pill').forEach(p => p.classList.remove('active'));
    event?.target?.classList.add('active');
    
    // Jump to the first slide matching filter if current doesn't match
    if (!matchesFilter(slides[current], filter)) {
      const first = slides.findIndex(s => matchesFilter(s, filter));
      if (first !== -1) showSlide(first);
    }
  }

  function toggleFullscreen() {
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen().catch(() => {});
    } else {
      document.exitFullscreen().catch(() => {});
    }
  }

  function copyCode(btn) {
    let codeElem = btn.nextElementSibling;
    if (!codeElem || codeElem.tagName !== 'PRE') {
      const parent = btn.closest('.code-box') || btn.parentElement;
      codeElem = parent.querySelector('pre');
    }
    if (!codeElem) return;
    const text = codeElem.innerText.replace(/^\\$\\s*/gm, '');
    navigator.clipboard.writeText(text).then(() => {
      const orig = btn.innerText;
      btn.innerText = 'Kopiert! ✓';
      btn.style.background = '#6de0ae';
      btn.style.color = '#07111f';
      setTimeout(() => {
        btn.innerText = orig;
        btn.style.background = '';
        btn.style.color = '';
      }, 1500);
    });
  }

  // Automatically wrap bare <pre> elements with code-box and copy button if not present
  document.querySelectorAll('pre').forEach(pre => {
    if (!pre.parentElement.classList.contains('code-box') && !pre.previousElementSibling?.classList.contains('copy-btn')) {
      const box = document.createElement('div');
      box.className = 'code-box';
      pre.parentNode.insertBefore(box, pre);
      const btn = document.createElement('button');
      btn.className = 'copy-btn';
      btn.innerText = 'Kopieren';
      btn.onclick = function() { copyCode(this); };
      box.appendChild(btn);
      box.appendChild(pre);
    }
  });

  window.addEventListener('keydown', (e) => {
    if (['INPUT', 'SELECT', 'TEXTAREA'].includes(document.activeElement?.tagName)) return;
    if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') {
      e.preventDefault(); nextSlide();
    } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
      e.preventDefault(); prevSlide();
    } else if (e.key === 'Home') {
      e.preventDefault(); showSlide(0);
    } else if (e.key === 'End') {
      e.preventDefault(); showSlide(slides.length - 1);
    } else if (e.key === 'f' || e.key === 'F') {
      toggleFullscreen();
    }
  });

  const hash = parseInt(window.location.hash.replace('#', ''), 10);
  if (!isNaN(hash) && hash >= 1 && hash <= slides.length) {
    showSlide(hash - 1);
  } else {
    showSlide(0);
  }
</script>
</body>
</html>
"""

full_html = html_header + slides_html + html_footer

TARGET_FILE = "/home/jaro/Documents/comptia_linux_plus/materials/linux-plus-xk0-005-praesentation-de.html"
LABS_FILE = "/home/jaro/Documents/comptia_linux_plus/materials/linux-plus-labs-de.html"

with open(TARGET_FILE, "w", encoding="utf-8") as f:
    f.write(full_html)

with open(LABS_FILE, "w", encoding="utf-8") as f:
    f.write(full_html)

print(f"Generated unified presentation {TARGET_FILE} with {len(assembled_slides)} slides.")
print(f"Synchronized {LABS_FILE}.")
