# Tcpdump

Tcpdump is a powerful command-line packet analyzer. It allows the user to display TCP/IP and other packets being transmitted or received over a network to which the computer is attached.

## Installation

Tcpdump is usually pre-installed on most Unix-like operating systems.

**macOS:**
Comes pre-installed.

**Debian/Ubuntu:**
```bash
sudo apt-get update
sudo apt-get install tcpdump
```

**Red Hat/CentOS:**
```bash
sudo dnf install tcpdump
```

## Basic Usage

Here are some basic Tcpdump commands. Note that you'll likely need to run these with `sudo`.

**Capture packets from a specific interface:**
```bash
sudo tcpdump -i [interface]
```
*Example:* `sudo tcpdump -i eth0`

**Capture a specific number of packets:**
```bash
sudo tcpdump -c [count]
```
*Example:* `sudo tcpdump -c 10`

**Capture packets from a specific host:**
```bash
sudo tcpdump host [ip-or-hostname]
```
*Example:* `sudo tcpdump host 1.1.1.1`

**Capture packets from a specific port:**
```bash
sudo tcpdump port [port-number]
```
*Example:* `sudo tcpdump port 443`

**Save captured packets to a file:**
```bash
sudo tcpdump -w [filename.pcap]
```
*Example:* `sudo tcpdump -w capture.pcap`

**Read packets from a file:**
```bash
tcpdump -r [filename.pcap]
```
*Example:* `tcpdump -r capture.pcap`
