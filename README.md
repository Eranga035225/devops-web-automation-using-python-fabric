# 🚀 Automated Web Server Provisioning & Remote Deployment using Python Fabric

## 📌 Overview
This project demonstrates automated provisioning and deployment of a web server across multiple remote machines using Python and Fabric. It eliminates manual configuration by enabling remote execution and lightweight orchestration through a single command.

---

## 🧠 Architecture

Script Execution Node:
- scriptbox (control node)

Target Servers:
- web01
- web02

The scriptbox connects to remote servers via SSH and executes deployment tasks.

---

## ⚙️ Features

- Automated Apache (`httpd`) installation
- Remote service management (start & enable)
- Website download and packaging
- Automated deployment to multiple remote servers
- Passwordless SSH authentication
- Hostname-to-IP mapping using `/etc/hosts`
- One-command multi-server deployment

---

## 🛠️ Tech Stack

- Python
- Fabric
- Linux (CentOS/Ubuntu)
- Apache (httpd)

---

## 🚀 How It Works

1. Establish SSH connection to remote servers  
2. Install required dependencies (`httpd`, `wget`, `zip`, `unzip`)  
3. Start and enable Apache service  
4. Download website template locally  
5. Package and transfer files to remote servers  
6. Deploy website to `/var/www/html`  
7. Restart Apache service  

---

## 📂 Project Structure
