<div align="center">

# 🌐 Computer Networks Laboratory

**B.M.S. College of Engineering, Bengaluru**
<br>
Department of Computer Science and Engineering

![Course](https://img.shields.io/badge/Course-25CS5PCCON-blue)
![Semester](https://img.shields.io/badge/Semester-5-green)
![Cisco Packet Tracer](https://img.shields.io/badge/Cisco-Packet%20Tracer-1BA0D7?logo=cisco&logoColor=white)
![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)

</div>

---

## 📖 About

This repository holds my lab work for the **Computer Networks Laboratory (25CS5PCCON)**.
**Part A** contains network topologies built and simulated in **Cisco Packet Tracer**.
**Part B** contains **Python** programs for congestion control, socket programming and error detection.
Each experiment has its own folder with the source files, a README and the outputs.

---

## 👨‍🎓 Student & Course Information

| Parameter | Details |
| :--- | :--- |
| **Student Name** | Priyanshu Sharan |
| **USN** | 1WA24CS223 |
| **Course Title** | Computer Networks |
| **Course Code** | 25CS5PCCON |
| **Semester** | 5th Semester |
| **Credits (L-T-P)** | 4 (3-0-1) |
| **Academic Year** | 2026-27 (Odd) |

---

## 🧪 Part A – Cisco Packet Tracer

| No. | Experiment | Folder |
| :---: | :--- | :--- |
| 1 | Configure DHCP within a LAN and outside a LAN | [`dhcp-within-and-outside-lan`](dhcp-within-and-outside-lan) |
| 2 | Configure a Web Server and DNS within a LAN | [`web-server-dns-within-lan`](web-server-dns-within-lan) |
| 3 | Access a router in the server room from a PC in the IT office using TELNET | [`telnet`](telnet) |
| 4 | Configure IP addresses on routers and explore ping replies, destination unreachable and request timed out | [`router-configuration`](router-configuration) |
| 5 | Configure a default route and static routes on routers | [`static-and-default-routing`](static-and-default-routing) |
| 6 | Configure the RIP routing protocol | [`rip`](rip) |
| 7 | Configure the OSPF routing protocol | [`ospf`](ospf) |
| 8 | Demonstrate the TTL / life of a packet | [`ttl`](ttl) |
| 9 | Build a VLAN and make PCs communicate within it | [`vlan`](vlan) |
| 10 | Build a WLAN and make nodes communicate wirelessly | [`wlan`](wlan) |
| 11 | Build a simple LAN and study the Address Resolution Protocol (ARP) | [`arp`](arp) |
| 12 | Send a simple PDU using a hub and a switch as connecting devices | [`hub-and-switch`](hub-and-switch) |

---

## 💻 Part B – Python Programs

| No. | Experiment | Folder |
| :---: | :--- | :--- |
| 1 | Congestion control using the Leaky Bucket algorithm | [`leaky-bucket`](leaky-bucket) |
| 2 | TCP client-server: the client sends a file name, the server returns its contents | [`tcp-socket-file-transfer`](tcp-socket-file-transfer) |
| 3 | UDP client-server: the client sends a file name, the server returns its contents | [`udp-socket-file-transfer`](udp-socket-file-transfer) |
| 4 | Error detection using CRC-CCITT (16-bit) | [`crc-ccitt`](crc-ccitt) |

---

## 🚀 Getting Started

**Packet Tracer experiments:** install [Cisco Packet Tracer](https://www.netacad.com/cisco-packet-tracer), then open the `.pkt` file inside any Part A folder.

**Python programs:** you need Python 3. No extra packages are required.

```bash
git clone https://github.com/priyanshusharan-cmd/computer-networks.git
cd computer-networks/leaky-bucket
python3 leaky-bucket.py
```

For the socket programs, start the server in one terminal and the client in another:

```bash
cd tcp-socket-file-transfer
python3 tcp-server.py     # terminal 1
python3 tcp-client.py     # terminal 2
```

---

## 🛠️ Tools Used

- Cisco Packet Tracer
- Python 3 (standard library only)

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
