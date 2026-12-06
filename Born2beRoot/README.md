*This project has been created as part of the 42 curriculum by pspuhler.*

# Born2beRoot

## Description

System administration project -> building a hardened Linux server (Debian, minimal, no GUI) inside a virtual machine under strict security rules.

**Top-Down Overview (Where are we in the universe?):**

```text
[Host PC]
   └── VirtualBox (Hypervisor + NAT Port Forwarding: Host 2222 -> Guest 4242/TCP)
         └── VM: pspuhler42 (Debian 13 Minimal, NO GUI)
               ├── Disk: Encrypted LVM (LUKS + Volume Group -> /, swap, /home, ...)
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
* **Partitioning:** Encrypted LVM (LUKS encryption) -> protects data if the `.vdi` is stolen + flexible partition resizing.
* **No GUI (no X.org / Wayland):** Minimal attack surface, minimal RAM/CPU usage -> pure server.
* **Users & Groups:** `root` (SSH login disabled) + standard user in `sudo` & `user42` groups.
* **Installed Services:** `openssh-server`, `ufw`, `sudo`, `libpam-pwquality`, `cron`, `bc`, `sysstat`.
* **Security Policies:**
  * **SSH:** Port `4242`, `PermitRootLogin no`.
  * **UFW:** Default `deny incoming`, `allow outgoing`, only port `4242` open.
  * **Password Policy:** Expires every `30` days, min. `2` days between changes, warning `7` days prior, min. `10` chars, at least 1 uppercase + 1 lowercase + 1 digit, max. `3` consecutive identical chars, no username in password, `7` new chars different from old password (excluding `root`).
  * **sudo:** Max. `3` attempts, custom error message, I/O logging in `/var/log/sudo/`, `requiretty`, restricted `secure_path`.

### 3. Comparisons

| Comparison | Option A | Option B | Verdict |
| :--- | :--- | :--- | :--- |
| **Debian vs. Rocky Linux** | **Debian:** Community-driven, `.deb` (`apt`/`aptitude`), AppArmor, UFW. | **Rocky Linux:** RHEL clone (Enterprise), `.rpm` (`dnf`), SELinux, firewalld. | Debian = leaner & faster setup; Rocky = enterprise standard. |
| **AppArmor vs. SELinux** | **AppArmor:** Path-based (rules per binary path), easier to maintain. | **SELinux:** Label-based (inode/filesystem labels), extremely granular, more complex. | AppArmor = pragmatic security; SELinux = maximum control. |
| **UFW vs. firewalld** | **UFW:** Simple frontend for `iptables`/`nftables`, static rules. | **firewalld:** Zone-based (public, home, dmz), dynamic updates without dropping connections. | UFW = ideal for single servers; firewalld = strong for complex networks. |
| **VirtualBox vs. UTM** | **VirtualBox:** Classic x86_64 hypervisor (Linux/Win/Intel Mac), widely used. | **UTM:** QEMU-based for macOS/Apple Silicon (ARM64), supports emulation & virtualization. | VirtualBox = 42 standard on x86; UTM = alternative for Apple Silicon. |


---

## Instructions

### 1. Verify System Base (inside VM as `root`)
```bash
head -n 2 /etc/os-release && hostname && lsblk && /usr/sbin/aa-status
```
* `os-release` -> OS & version
* `hostname` -> `<login>42`
* `lsblk` -> disks, partitions & encrypted LVM (`crypt` + `lvm`)
* `aa-status` -> AppArmor active

### 2. Packages, SSH & Firewall
```bash
apt update && apt install -y sudo ufw libpam-pwquality bc sysstat cron
```
* **SSH (`/etc/ssh/sshd_config`):** `Port 4242` & `PermitRootLogin no` -> `systemctl restart ssh`
* **UFW:**
  ```bash
  ufw default deny incoming && ufw default allow outgoing && ufw allow 4242 && ufw enable
  ```
* **Connect from Host (via VirtualBox NAT Port Forwarding `2222 -> 4242`):**
  ```bash
  ssh <user>@localhost -p 2222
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
  Defaults secure_path="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/snap/bin"
  ```
* **Groups:** `groupadd -f user42 && usermod -aG sudo,user42 <user>`
* **Aging (`/etc/login.defs` + existing users):**
  ```bash
  chage -M 30 -m 2 -W 7 <user> && chage -M 30 -m 2 -W 7 root
  ```
* **Complexity (`/etc/pam.d/common-password`):**
  ```text
  password requisite pam_pwquality.so retry=3 minlen=10 difok=7 maxrepeat=3 dcredit=-1 ucredit=-1 lcredit=-1 reject_username enforce_for_root
  ```
* **Update passwords:** `passwd <user>` & `passwd root`

### 4. Monitoring & Cron
* Script located at `/usr/local/bin/monitoring.sh` (`chmod +x /usr/local/bin/monitoring.sh`) -> gathers architecture, physical/vCPU, RAM, disk, CPU load (via `/proc/stat`), last boot, LVM status, TCP connections, user logins, IP/MAC & `sudo` count -> broadcasts via `wall`.
* **Cronjob (`crontab -e` as `root`):**
  ```text
  */10 * * * * /usr/local/bin/monitoring.sh
  ```
* **Pause monitoring without modifying the script (typical eval task):**
  ```bash
  systemctl stop cron
  ```

### 5. Submission (`signature.txt`)
1. Cleanly shut down VM: `shutdown -h now`
2. Generate SHA-1 hash of `.vdi` (on host):
   ```bash
   sha1sum /sgoinfre/students/pspuhler/pspuhler42/pspuhler42.vdi | awk '{print $1}' > signature.txt
   ```
3. **Important:** Do **not** boot the VM afterward (every boot alters the hash). Ensure **no snapshots** exist before evaluation.

---

## Cheatsheet

| What to check? | Command |
| :--- | :--- |
| **OS & AppArmor** | `head -n 2 /etc/os-release && /usr/sbin/aa-status` |
| **Partitions / LVM** | `lsblk` |
| **UFW Rules** | `sudo ufw status numbered` |
| **SSH Port & Status** | `ss -tunlp` & `systemctl status ssh` |
| **Users & Groups** | `id <user>` / `getent group user42` |
| **Create new user** | `sudo adduser <new>` -> `sudo usermod -aG user42 <new>` |
| **Change hostname** | `sudo hostnamectl set-hostname <new>` + edit `/etc/hosts` -> `reboot` |
| **Password Policy** | `sudo chage -l <user>` & `grep pwquality /etc/pam.d/common-password` |
| **Sudo Logs** | `sudo cat /var/log/sudo/sudo.log` |
| **Cron Status & Logs** | `sudo crontab -l` & `sudo journalctl -u cron -n 10 --no-pager` |
| **Stop Monitoring** | `sudo systemctl stop cron` (restart: `sudo systemctl start cron`) |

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
* **Used for:** Debugging configuration issues (`wall`/TTY behavior on Debian 13, `sudoers` permissions, `monitoring.sh` CPU load calculation via `/proc/stat` and disk formatting), conceptual questions (NAT port forwarding, `visudo` directives), and structuring this README.
* **Independently executed & verified:** Full VM installation, encrypted LVM partitioning, all system configurations, SSH/UFW/PAM/Cron verification, and `signature.txt` generation.
