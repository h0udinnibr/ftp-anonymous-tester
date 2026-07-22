# FTP Anonymous Tester

A simple Python tool for checking whether an FTP server allows anonymous authentication.

> This project is intended **only for educational purposes and authorized security assessments**.

---

## Features

- Connects to an FTP server (default port 21)
- Displays the FTP banner
- Attempts anonymous authentication
- Lists directory contents if login is successful
- Handles connection and authentication errors

---

## Requirements

- Python 3.10+

No external libraries are required.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/ftp-anonymous-tester.git
```

Enter the project directory:

```bash
cd ftp-anonymous-tester
```

Run the script:

```bash
python ftp_anonymous_tester.py
```

---

## Example

```
Enter an IP Address:
192.168.1.10

Server: 192.168.1.10

Banner:
220 ProFTPD Server

Login anônimo permitido.
```

---

## Project Structure

```
ftp-anonymous-tester/
│
├── ftp_anonymous_tester.py
├── README.md
├── LICENSE
├── .gitignore
└── requirements.txt
```

---

## Disclaimer

This tool should only be used against systems that you own or for which you have explicit authorization.

Unauthorized testing may violate laws and organizational policies.

---

## Author

Developed by **h0udinni**
