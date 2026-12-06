*This project has been created as part of the 42 curriculum by pspuhler.*

# Born2beRoot

## Description

System administration project -> building a hardened Linux server (Debian, minimal, no GUI) inside a virtual machine under strict security rules.

**Top-Down Overview:**

```text
[Host PC]
   └── VirtualBox (Hypervisor + NAT Port Forwarding: Host 2222 -> Guest 4242/TCP)
         └── VM: pspuhler42 (Debian 13 Minimal, NO GUI)
               ├── Disk: Encrypted LVM (LUKS + Volume Group -> /, swap)
               ├── Security Layer
               │     ├── AppArmor (Kernel-level MAC)
               │     ├── UFW (Firewall: deny all incoming except port 4242)
               │     ├── SSH (Port 4242, PermitRootLogin no)
               │     ├── sudo (strict rules + input/output logging)
               │     └── PAM pwquality + login.defs (Password Policy)
               └── Automation
                     └── cron (every 10 min) -> /usr/local/bin/monitoring.sh -> wall (Broadcast)
```

---

## Project Description & Technical Choices

### 1. OS Choice: Debian (Stable)
* **Why Debian?** Minimalist, rock-solid stability, massive documentation, `apt` + `UFW` + `AppArmor` out of the box -> ideal for a first server setup.
* **Pros:** Low resource footprint, simple package management, beginner-friendly security tooling.
* **Cons:** Older package versions compared to rolling releases, less enterprise-focused than RHEL clones.

### 2. Architecture & Design Choices
* **Partitioning:** Encrypted LVM (LUKS) -> protects data if `.vdi` is stolen + flexible partition resizing.
* **No GUI (no X.org / Wayland):** Minimal attack surface, minimal RAM/CPU usage -> pure server.
* **Users & Groups:** `root` (SSH login disabled) + `pspuhler` in `sudo` & `user42`.
* **Installed Services:** `openssh-server`, `ufw`, `sudo`, `libpam-pwquality`, `cron`, `bc`, `sysstat`.
* **Security Policies:**
  * **SSH:** Port `4242`, `PermitRootLogin no`.
  * **UFW:** Default `deny incoming`, `allow outgoing`, only port `4242` open.
  * **Password Policy:** Expires every `30` days, min. `2` days between changes, warning `7` days prior, min. `10` chars, >= 1 uppercase + >= 1 lowercase + >= 1 digit, max. `3` consecutive identical chars, no username, `7` new chars different from old password (excluding `root`).
  * **sudo:** Max. `3` attempts, custom error message, I/O logging in `/var/log/sudo/`, `requiretty`, restricted `secure_path`.

### 3. Mandatory Comparisons

| Comparison | Option A | Option B | Verdict |
| :--- | :--- | :--- | :--- |
| **Debian vs. Rocky Linux** | **Debian:** Community-driven, `.deb` (`apt`/`aptitude`), AppArmor, UFW. | **Rocky Linux:** RHEL clone (Enterprise), `.rpm` (`dnf`), SELinux, firewalld. | Debian = leaner & faster setup; Rocky = enterprise standard. |
| **AppArmor vs. SELinux** | **AppArmor:** Path-based (rules per binary path), easier to maintain. | **SELinux:** Label-based (inode/filesystem labels), extremely granular, more complex. | AppArmor = pragmatic security; SELinux = maximum control. |
| **UFW vs. firewalld** | **UFW:** Simple frontend for `iptables`/`nftables`, static rules. | **firewalld:** Zone-based (public, home, dmz), dynamic updates without dropping connections. | UFW = ideal for single servers; firewalld = strong for complex networks. |
| **VirtualBox vs. UTM** | **VirtualBox:** Classic x86_64 hypervisor (Linux/Win/Intel Mac), widely used. | **UTM:** QEMU-based for macOS/Apple Silicon (ARM64), supports emulation & virtualization. | VirtualBox = 42 standard on x86; UTM = alternative for Apple Silicon. |

---

## Instructions

### 1. Base Verification (inside VM as `root`)
```bash
head -n 2 /etc/os-release && hostname && lsblk && /usr/sbin/aa-status
```

### 2. Packages, SSH & Firewall
```bash
apt update && apt install -y sudo ufw libpam-pwquality bc sysstat cron
```
* **SSH (`/etc/ssh/sshd_config`):** `Port 4242` & `PermitRootLogin no` -> `systemctl restart ssh`
* **UFW:**
  ```bash
  ufw default deny incoming && ufw default allow outgoing && ufw allow 4242 && ufw enable
  ```
* **Connect from Host (NAT Port Forwarding `2222 -> 4242/TCP`):**
  ```bash
  ssh pspuhler@localhost -p 2222
  ```

### 3. Sudo, Users & Password Policy
* **Log folder:** `mkdir -p /var/log/sudo`
* **`visudo` (`/etc/sudoers`):**
  ```text
  Defaults passwd_tries=3
  Defaults badpass_message="WRONG PASSWORD"
  Defaults logfile="/var/log/sudo/sudo.log"
  Defaults log_input, log_output
  Defaults iolog_dir="/var/log/sudo"
  Defaults requiretty
  Defaults secure_path="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
  ```
* **Groups:** `groupadd -f user42 && usermod -aG sudo,user42 pspuhler`
* **Aging (`/etc/login.defs` + existing users):**
  ```bash
  chage -M 30 -m 2 -W 7 pspuhler && chage -M 30 -m 2 -W 7 root
  ```
* **Complexity (`/etc/pam.d/common-password`):**
  ```text
  password requisite pam_pwquality.so retry=3 minlen=10 difok=7 maxrepeat=3 dcredit=-1 ucredit=-1 lcredit=-1 reject_username enforce_for_root
  ```

### 4. Monitoring & Cron
* Script: `/usr/local/bin/monitoring.sh` (`chmod +x /usr/local/bin/monitoring.sh`) -> broadcasts system stats via `wall`.
* **Cron (`crontab -e` as `root`):**
  ```text
  */10 * * * * /usr/local/bin/monitoring.sh
  ```

### 5. Submission (`signature.txt`)
1. Cleanly shut down VM: `shutdown -h now`
2. Generate SHA-1 hash of `.vdi` (on host):
   ```bash
   sha1sum /sgoinfre/students/pspuhler/pspuhler42/pspuhler42.vdi | awk '{print $1}' > signature.txt
   ```
3. Do **not** boot the VM afterward (every boot alters the hash). Ensure **no snapshots** exist before evaluation.

---

## Evaluation Cheatsheet

### Part 1: Preliminaries
1. Clone Git repo -> verify `signature.txt` matches `sha1sum <vm>.vdi` (before booting!).
2. Ensure **no snapshots** exist at evaluation start (duplicate `.vdi` or create/delete snapshot during eval if needed).
3. Boot VM -> LUKS disk passphrase requested -> no GUI -> login with `pspuhler` (not `root`).

---

### Part 2: Core Theory (Quick Answers)
* **What is a VM & how does it work?**
  * Software-defined computer running inside a physical host via a hypervisor (VirtualBox).
  * Borrows dedicated CPU, RAM, and virtual disk (`.vdi`) from the host -> isolated sandbox; cannot interfere with host OS.
* **Purpose of VMs:**
  * Run different OSs, test software/malware safely (sandboxing), isolate dev/test environments, deploy cloud servers.
* **`apt` vs. `aptitude`:**
  * `apt` = lower-level/standard CLI package manager.
  * `aptitude` = higher-level package manager with interactive text UI + stronger automatic dependency conflict resolution.
* **AppArmor:**
  * Linux kernel security module (MAC) -> restricts program capabilities (files, network, sockets) using **path-based** profiles.
* **LVM (Logical Volume Manager):**
  * Storage virtualization layer -> Physical Volumes (PV) -> pooled into Volume Groups (VG) -> carved into Logical Volumes (LV).
  * Benefit: resize/manage virtual partitions dynamically without repartitioning physical disks.
* **sudo:**
  * *SuperUser DO* -> temporarily elevates privileges for specific commands without logging in as `root` (safer + auditable).
* **UFW (Uncomplicated Firewall):**
  * Simple CLI frontend for `iptables`/`nftables` -> filters incoming/outgoing network traffic by port/protocol.
* **SSH (Secure Shell):**
  * Encrypted network protocol -> secure remote login, command execution, and file transfer over untrusted networks (replaces insecure Telnet/FTP).
* **cron:**
  * Unix job scheduler -> runs commands/scripts automatically at fixed times or intervals (defined in `crontab`).
* **Password Policy Pros & Cons:**
  * *Pros:* Harder to brute-force/guess, enforces unique passwords, limits damage if leaked (30-day rotation).
  * *Cons:* Harder to remember -> users may write them down or pick predictable patterns; must update existing passwords after policy changes.

---

### Part 3: Cheatsheet

| Section | Task | Command |
| :--- | :--- | :--- |
| **Simple Setup** | Check OS is Debian | `head -n 2 /etc/os-release` or `uname -o` |
| | Check AppArmor active | `sudo /usr/sbin/aa-status` |
| | Check UFW active | `sudo ufw status` |
| | Check SSH active | `sudo systemctl status ssh` |
| **Users & Groups** | Check `pspuhler` groups (`sudo`, `user42`) | `id pspuhler` or `groups pspuhler` |
| | Create new user (tests password policy) | `sudo adduser <new_user>` |
| | Check password aging (`30`/`2`/`7`) | `sudo chage -l <user>` |
| | Show password policy config files | `grep -E "^PASS_" /etc/login.defs` & `grep pwquality /etc/pam.d/common-password` |
| | Create `evaluating` group & add user | `sudo groupadd evaluating && sudo usermod -aG evaluating <new_user>` |
| | Verify group membership | `groups <new_user>` |
| **Hostname & LVM** | Check hostname (`pspuhler42`) | `hostname` |
| | Change hostname & reboot | `sudo hostnamectl set-hostname <new>` + edit `/etc/hosts` -> `sudo reboot` |
| | Restore original hostname | `sudo hostnamectl set-hostname pspuhler42` + edit `/etc/hosts` -> `sudo reboot` |
| | View partitions & encrypted LVM | `lsblk` |
| **sudo** | Check `sudo` installed | `dpkg -l \| grep sudo` |
| | Add new user to `sudo` group | `sudo usermod -aG sudo <new_user>` |
| | Show `sudo` rules | `sudo grep "^Defaults" /etc/sudoers` |
| | Verify `/var/log/sudo/` & logs | `sudo ls -la /var/log/sudo/` & `sudo cat /var/log/sudo/sudo.log` |
| | Trigger & verify log update | `sudo apt update && sudo tail -n 5 /var/log/sudo/sudo.log` |
| **UFW** | Check UFW installed & active | `dpkg -l \| grep ufw` & `sudo ufw status numbered` |
| | Open port `8080` & verify | `sudo ufw allow 8080 && sudo ufw status numbered` |
| | Delete port `8080` rule | `sudo ufw delete <rule_number>` |
| **SSH** | Check SSH installed & port `4242` only | `dpkg -l \| grep openssh-server` & `sudo ss -tunlp \| grep 4242` |
| | Verify `PermitRootLogin no` | `sudo grep -E "^(Port\|PermitRootLogin)" /etc/ssh/sshd_config` |
| | Test `root` SSH blocked (from host) | `ssh root@localhost -p 2222` *(must fail)* |
| | Test new user SSH login (from host) | `ssh <new_user>@localhost -p 2222` *(must succeed)* |
| **Monitoring & Cron** | Show script code | `cat /usr/local/bin/monitoring.sh` |
| | Show root crontab | `sudo crontab -l` |
| | Change interval to every 1 min | `sudo crontab -e` -> `*/1 * * * * /usr/local/bin/monitoring.sh` |
| | Check cron execution logs | `sudo journalctl -u cron -n 10 --no-pager` |
| | Stop script without modifying it (persist across reboot) | `sudo crontab -e` -> comment line with `#` -> `sudo reboot` *(or `sudo systemctl disable --now cron`)* |

---

## Resources

### Documentation & References
* [Debian Administrator's Handbook](https://debian-handbook.info/)
* [OpenSSH `sshd_config` Manpage](https://man.openbsd.org/sshd_config)
* [UFW Documentation (Debian Wiki)](https://wiki.debian.org/Uncomplicated%20Firewall%20%28ufw%29)
* [Sudoers Manual](https://www.sudo.ws/docs/man/sudoers.man/)
* [PAM `pam_pwquality` Manpage](https://man7.org/linux/man-pages/man8/pam_pwquality.8.html)
* [VirtualBox Networking / NAT Port Forwarding](https://www.virtualbox.org/manual/ch06.html)

### AI Usage
* **Used for:** Debugging configuration issues (`wall`/TTY behavior on Debian 13, `sudoers` permissions, `monitoring.sh` CPU load calculation via `/proc/stat` and disk formatting), conceptual questions (NAT port forwarding, `visudo` directives), and structuring this README and evaluation cheatsheet.
* **Independently executed & verified:** Full VM installation, encrypted LVM partitioning, all system configurations, SSH/UFW/PAM/Cron verification, and `signature.txt` generation.
