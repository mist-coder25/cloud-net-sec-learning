# Linux Command Cheat Sheet – Day 2

## Filesystem Navigation

| Command | Purpose |
|---|---|
| `pwd` | Display current directory |
| `ls` | List files and directories |
| `ls -l` | Detailed listing |
| `ls -la` | Include hidden files |
| `cd /` | Navigate to root |
| `cd ..` | Move to parent directory |
| `cd ~` | Navigate to home |
| `mkdir name` | Create directory |
| `touch file.txt` | Create an empty file |

## User Management

| Command | Purpose |
|---|---|
| `whoami` | Show current username |
| `id` | Display UID, GID and groups |
| `groups` | Display group memberships |
| `sudo adduser username` | Create a user |
| `sudo userdel username` | Delete a user |
| `sudo passwd username` | Set or change user password |
| `sudo usermod -aG group user` | Add user to supplementary group |

## Group Management

| Command | Purpose |
|---|---|
| `sudo groupadd groupname` | Create a group |
| `sudo groupdel groupname` | Delete a group |
| `getent group groupname` | Display group information |
| `getent passwd username` | Display user account information |

## Permissions and Ownership

| Command | Purpose |
|---|---|
| `ls -l` | View permissions |
| `chmod 755 file` | Set numeric permissions |
| `chmod 600 file` | Owner read/write only |
| `chmod u+x file` | Add execute permission for owner |
| `chown user file` | Change file owner |
| `chown user:group file` | Change owner and group |
| `umask` | Display current permission mask |

## Shared Directory Example

```bash
sudo mkdir /shared
sudo chown root:developers /shared
sudo chmod 2770 /shared
ls -ld /shared
```

## Testing Access as Another User

```bash
sudo -u developer1 touch /shared/dev1.txt
sudo -u tester1 touch /shared/tester.txt
sudo ls -l /shared
```

## Account and System Information

| Command | Purpose |
|---|---|
| `hostname` | Display hostname |
| `cat /etc/os-release` | Display Linux distribution details |
| `cat /etc/passwd` | Display user account database |
| `cat /etc/group` | Display group database |
| `getent group sudo` | Display sudo group information |
| `sudo -l` | Display current user's sudo privileges |

## Important Permission Values

| Numeric value | Permission |
|---:|---|
| 0 | --- |
| 1 | --x |
| 2 | -w- |
| 3 | -wx |
| 4 | r-- |
| 5 | r-x |
| 6 | rw- |
| 7 | rwx |

Remember:

- `r = 4`
- `w = 2`
- `x = 1`

Example: `chmod 750 file`

- Owner: rwx
- Group: r-x
- Others: ---

**Note:** This is the Day 2 command reference. Additional commands will be added as the Linux learning roadmap progresses.
