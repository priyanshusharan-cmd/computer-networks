<div align="center">

# 🌐 Computer Networks Laboratory

### 25CS5PCCON · B.M.S. College of Engineering

*Network topologies simulated in Cisco Packet Tracer, plus networking programs written in Python*

![Cisco Packet Tracer](https://img.shields.io/badge/Cisco-Packet%20Tracer-1BA0D7?style=for-the-badge&logo=cisco&logoColor=white)
![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Experiments](https://img.shields.io/badge/Experiments-16-purple?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**Priyanshu Sharan** · 1WA24CS223 · 5th Semester, Section O · Department of CSE

</div>

---

## 👨‍🎓 Student & Course Information

<div align="center">

| Student | Details | Course | Details |
|---|---|---|---|
| **Name** | Priyanshu Sharan | **Course Title** | Computer Networks |
| **USN** | 1WA24CS223 | **Course Code** | 25CS5PCCON |
| **Semester** | 5th Semester | **Credits (L-T-P)** | 4 (3-0-1) |
| **Department** | Computer Science and Engineering | **Faculty** | Prof. Annapurna Nagosa Solanki |
| **Institution** | B.M.S. College of Engineering | **Academic Year** | 2026-27 (Odd) |

</div>

---

## 🧪 Part A · Cisco Packet Tracer

<div align="center">

| | Experiment | Concepts | Folder |
|:-:|---|---|---|
| 📡 | **DHCP within a LAN and outside a LAN** | DHCP pools, relay (`ip helper-address`) | [`dhcp-within-and-outside-lan`](dhcp-within-and-outside-lan) |
| 🌍 | **Web Server and DNS within a LAN** | HTTP, DNS A records | [`web-server-dns-within-lan`](web-server-dns-within-lan) |
| 💻 | **TELNET: remote access to a router** | VTY lines, enable secret | [`telnet`](telnet) |
| 🔌 | **Router IP configuration and ping responses** | Reply, unreachable, timed out | [`router-configuration`](router-configuration) |
| 🛣️ | **Static and default routing** | `ip route`, `0.0.0.0/0` | [`static-and-default-routing`](static-and-default-routing) |
| 🔁 | **RIP routing protocol** | Distance vector, hop count | [`rip`](rip) |
| 🗺️ | **OSPF routing protocol** | Link state, areas | [`ospf`](ospf) |
| ⏳ | **TTL / life of a packet** | TTL decrement per hop | [`ttl`](ttl) |
| 🏷️ | **VLAN** | Port assignment, 802.1Q trunk | [`vlan`](vlan) |
| 📶 | **WLAN** | SSID, wireless clients | [`wlan`](wlan) |
| 🔎 | **Address Resolution Protocol (ARP)** | IP → MAC mapping, ARP table | [`arp`](arp) |
| 🔀 | **Hub and switch as connecting devices** | Flooding vs MAC table | [`hub-and-switch`](hub-and-switch) |

</div>

## 💻 Part B · Python Programs

<div align="center">

| | Program | Concepts | Folder |
|:-:|---|---|---|
| 🪣 | **Leaky Bucket congestion control** | Constant output rate, overflow drop | [`leaky-bucket`](leaky-bucket) |
| 🔗 | **TCP client-server file transfer** | `SOCK_STREAM`, connection oriented | [`tcp-socket-file-transfer`](tcp-socket-file-transfer) |
| 📨 | **UDP client-server file transfer** | `SOCK_DGRAM`, connectionless | [`udp-socket-file-transfer`](udp-socket-file-transfer) |
| 🧮 | **CRC-CCITT (16-bit) error detection** | Modulo-2 division, x¹⁶+x¹²+x⁵+1 | [`crc-ccitt`](crc-ccitt) |

</div>

---

## 🔍 Highlights

<table>
<tr>
<td width="50%" align="center">

**🗺️ OSPF: topology, config and routing table**

<img src="ospf/output.png" width="100%">

</td>
<td width="50%" align="center">

**🏷️ VLAN: PCs grouped by VLAN**

<img src="vlan/output.png" width="100%">

</td>
</tr>
<tr>
<td width="50%" align="center">

**🔎 ARP: PDU details at PC0**

<img src="arp/output-2.png" width="100%">

</td>
<td width="50%" align="center">

**🪣 Leaky Bucket: packet flow table**

<img src="leaky-bucket/leaky-bucket-output-1.png" width="100%">

</td>
</tr>
</table>

---

## 🧠 How each experiment works

<details>
<summary><b>📡 DHCP within and outside a LAN</b></summary>

<br>

A server running DHCP hands out IP addresses, gateways and DNS settings to hosts automatically. For hosts on another network, the router forwards their DHCP broadcasts to the server using **`ip helper-address`** (a DHCP relay), and the server picks an address from the matching pool.

</details>

<details>
<summary><b>🌍 Web Server and DNS</b></summary>

<br>

One server hosts a web page over HTTP, another holds a DNS **A record** mapping a domain name to the web server's IP. Clients open the site by name in the Packet Tracer browser.

</details>

<details>
<summary><b>💻 TELNET</b></summary>

<br>

The router's **VTY lines** are given a password and an **enable secret** is set. A PC in the IT office then runs `telnet <router-ip>`, logs in, and configures the router remotely.

</details>

<details>
<summary><b>🔌 Router configuration and ping responses</b></summary>

<br>

IP addresses are set on router interfaces with `ip address` and `no shutdown`. Pinging before routes exist shows **request timed out** and **destination unreachable**; once routing is in place, pings return **replies**.

</details>

<details>
<summary><b>🛣️ Static and default routing</b></summary>

<br>

Middle routers get **static routes** (`ip route <network> <mask> <next-hop>`) to every remote network. Edge routers use a single **default route** `ip route 0.0.0.0 0.0.0.0 <next-hop>` for everything they don't know.

</details>

<details>
<summary><b>🔁 RIP</b></summary>

<br>

Each router advertises its directly connected networks with `router rip` and `network`. Routers share their routing tables with neighbours every 30 seconds and pick the path with the fewest **hops** (maximum 15).

</details>

<details>
<summary><b>🗺️ OSPF</b></summary>

<br>

`router ospf 1` with `network <ip> <wildcard> area 0` on each router. Routers flood **link-state advertisements**, build a full map of the network and run **Dijkstra's shortest path** algorithm. Learned routes appear as `O` in `show ip route`.

</details>

<details>
<summary><b>⏳ TTL / life of a packet</b></summary>

<br>

In **simulation mode** a ping is followed hop by hop. The PDU details at each router show the IP header's **TTL** going down by one per router. A packet whose TTL reaches 0 is discarded.

</details>

<details>
<summary><b>🏷️ VLAN</b></summary>

<br>

VLANs are created on the switch and access ports assigned with `switchport access vlan <id>`. The switch-to-router link is a **802.1Q trunk**. PCs in the same VLAN can ping each other, while each VLAN stays its own broadcast domain.

</details>

<details>
<summary><b>📶 WLAN</b></summary>

<br>

A wireless router is set up with an **SSID** and security key. PCs and laptops get wireless adapters, join the network, and get addresses so they can ping each other without cables.

</details>

<details>
<summary><b>🔎 ARP</b></summary>

<br>

Before PC0 can send to another host, it broadcasts an **ARP request** asking who owns the target IP. The owner replies with its **MAC address**, and both store the pair in their ARP tables (`arp -a`).

</details>

<details>
<summary><b>🔀 Hub and switch</b></summary>

<br>

A **hub** repeats every frame out of every port. A **switch** learns which MAC address sits on which port and forwards frames only where they need to go. Simple PDUs and pings show the difference.

</details>

<details>
<summary><b>🪣 Leaky Bucket</b></summary>

<br>

Packets arrive in bursts and pour into a bucket of fixed capacity. The bucket leaks at a **constant output rate**. Anything that doesn't fit when the bucket is full is **dropped**, which smooths bursty traffic into a steady stream.

</details>

<details>
<summary><b>🔗 TCP and 📨 UDP file transfer</b></summary>

<br>

The client sends a file name and the server replies with the file's contents, or an error if it doesn't exist. The **TCP** version opens a connection first (`SOCK_STREAM`), while the **UDP** version sends single datagrams with no connection (`SOCK_DGRAM`).

</details>

<details>
<summary><b>🧮 CRC-CCITT</b></summary>

<br>

The data is padded with 16 zeros and divided (modulo-2) by the generator `10001000000100001` (x¹⁶ + x¹² + x⁵ + 1). The remainder is the **CRC**, appended to the data. The receiver divides again: a remainder of all zeros means **no error**.

</details>

---

## 📁 Repository structure

```
computer-networks/
├── dhcp-within-and-outside-lan/
│   ├── dhcp-within-lan.pkt
│   ├── dhcp-outside-lan.pkt
│   ├── output.png
│   └── README.md
├── web-server-dns-within-lan/
├── telnet/
├── router-configuration/
├── static-and-default-routing/
├── rip/
├── ospf/
├── ttl/
├── vlan/
├── wlan/
├── arp/
├── hub-and-switch/
├── leaky-bucket/
│   ├── leaky-bucket.py
│   ├── leaky-bucket-output-1.png
│   └── README.md
├── tcp-socket-file-transfer/
├── udp-socket-file-transfer/
├── crc-ccitt/
├── LICENSE
└── README.md
```

Every folder has a `README.md` with the aim, files and output.

---

## 🚀 Getting started

**Packet Tracer experiments:** install [Cisco Packet Tracer](https://www.netacad.com/cisco-packet-tracer) and open the `.pkt` file in any Part A folder.

**Python programs:** Python 3 with the standard library only, so there is nothing to install.

```bash
# Clone the repository
git clone https://github.com/priyanshusharan-cmd/computer-networks.git
cd computer-networks

# Run any program
python3 leaky-bucket/leaky-bucket.py
```

For the socket programs, start the server first, then the client in a second terminal:

```bash
cd tcp-socket-file-transfer
python3 tcp-server.py     # terminal 1
python3 tcp-client.py     # terminal 2
```

---

## 📖 Reference

James F. Kurose and Keith W. Ross, *Computer Networking: A Top-Down Approach*, Pearson.

---

<div align="center">

Made by **Priyanshu Sharan** · B.M.S. College of Engineering, Bengaluru

⭐ If you found this repository useful, consider giving it a star!

</div>
