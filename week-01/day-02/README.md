# Day 2 – Linux Fundamentals & User Management

## Overview

Day 2 focused on Linux fundamentals, filesystem navigation, user and group management, Linux permissions, and practical administration using an AWS EC2 Ubuntu server.

**Environment:**
- Cloud Provider: AWS
- Service: Amazon EC2
- Operating System: Ubuntu Linux
- Access Method: SSH
- Shell: Bash

## 1. Linux Fundamentals

Learned the basic components of a Linux system:

- Kernel
- Shell
- Applications
- Linux command-line interface (CLI)

## 2. Linux Filesystem Hierarchy

Explored important Linux directories:

| Directory | Purpose |
|---|---|
| `/` | Root of the filesystem |
| `/home` | Regular users' home directories |
| `/root` | Root user's home directory |
| `/etc` | System configuration files |
| `/var` | Variable data, logs and application data |
| `/tmp` | Temporary files |
| `/bin` | Essential user commands |
| `/sbin` | System administration commands |
| `/usr` | User applications and utilities |
| `/boot` | Boot-related files |
| `/dev` | Device files |
| `/proc` | Process and kernel information |
| `/sys` | Kernel and device information |
| `/opt` | Optional software |
| `/mnt` | Temporary mount points |
| `/media` | Removable media mount points |
| `/run` | Runtime system data |

### Navigation commands

Practised:

- `pwd`
- `ls`
- `ls -l`
- `ls -la`
- `cd`
- `cd ..`
- `cd ~`
- `cd /`

Also learned:
- Absolute paths
- Relative paths
- Parent directory (`..`)
- Current directory (`.`)
- Home directory (`~`)

## 3. Linux Users and Groups

Learned how Linux manages users and groups.

### Users created

- `developer1`
- `developer2`
- `tester1`

### Groups created

- `developers`
- `testers`

### Group membership

| User | Groups |
|---|---|
| developer1 | developers |
| developer2 | developers |
| tester1 | testers |

### Commands practised

```bash
whoami
id
groups
getent passwd ubuntu
getent group developers
getent group testers
sudo adduser developer1
sudo adduser developer2
sudo adduser tester1
sudo groupadd developers
sudo groupadd testers
sudo usermod -aG developers developer1
sudo usermod -aG developers developer2
sudo usermod -aG testers tester1
```

## 4. Linux File Permissions

Learned the three basic permission types:

| Permission | Meaning | Numeric value |
|---|---|---:|
| r | Read | 4 |
| w | Write | 2 |
| x | Execute | 1 |

### Permission categories

- Owner
- Group
- Others

### Numeric permissions

| Number | Permission |
|---:|---|
| 7 | rwx |
| 6 | rw- |
| 5 | r-x |
| 4 | r-- |
| 0 | --- |

Examples:

```bash
chmod 600 file.txt
chmod 644 file.txt
chmod 755 script.sh
chmod 770 directory
```

## 5. Shared Directory Practical

Created a shared directory for the developers group.

### Commands used

```bash
sudo mkdir /shared
sudo chown root:developers /shared
sudo chmod 2770 /shared
ls -ld /shared
```

### Result

```text
drwxrws--- 2 root developers ... /shared
```

### Understanding the permission

- Owner: root
- Group: developers
- Owner permissions: read, write, execute
- Group permissions: read, write, execute
- Others: no access
- Special permission: setgid

### Access testing

Created a file as developer1:

```bash
sudo -u developer1 touch /shared/dev1.txt
sudo ls -l /shared
```

Verified that the file belonged to:

- Owner: developer1
- Group: developers

Tested access as tester1:

```bash
sudo -u tester1 touch /shared/tester.txt
```

The operation was denied because tester1 was not a member of developers.

**Learning:** Linux permissions can restrict access based on ownership and group membership.

## 6. Important Concepts Learned

- Every Linux user has a UID.
- Every Linux group has a GID.
- A user has a primary group and may have supplementary groups.
- `usermod -aG` adds supplementary group membership without replacing existing memberships.
- `chmod` changes permissions.
- `chown` changes ownership.
- The setgid bit on a directory makes newly created files inherit the directory's group.
- Linux applies permissions to the user accessing a resource, not simply the user currently logged into the terminal.

## 7. Practical Learning Outcome

Successfully:

- Connected to an Ubuntu EC2 instance using SSH.
- Explored the Linux filesystem.
- Created three Linux users.
- Created two Linux groups.
- Assigned users to groups.
- Created a shared directory.
- Assigned directory ownership to the developers group.
- Applied setgid directory permissions.
- Tested access restrictions using different Linux users.

## Conclusion

Day 2 provided hands-on experience with Linux filesystem navigation, user and group administration, and file permissions.

These concepts are important for Linux server administration, cloud infrastructure, and DevOps engineering.
