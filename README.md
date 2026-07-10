# 🚀 Automated Remote Execution & Web Server Orchestration using Python Fabric

A lightweight infrastructure automation project that demonstrates **remote execution, server provisioning, and web server deployment** across multiple Linux virtual machines using **Python Fabric**, **SSH**, and **Vagrant**.

This project eliminates repetitive manual server configuration by enabling centralized deployment through a single automation script.

---

# 📖 Overview

Managing multiple Linux servers manually can quickly become repetitive and error-prone. This project automates the provisioning and deployment process by leveraging **Python Fabric** for remote execution and **Vagrant** for infrastructure provisioning.

Using a single command, the automation script connects to multiple servers, installs Apache, configures services, deploys a website, and ensures all target machines remain consistently configured.

---

# 🏗️ Architecture

<p align="center">
<img src="architecture.png" width="1000">
</p>

---

# ⚙️ Technology Stack

| Category | Technologies |
|-----------|--------------|
| Programming | Python |
| Automation | Fabric |
| Virtualization | Vagrant |
| Operating System | Linux |
| Remote Access | SSH |
| Web Server | Apache HTTP Server |
| Shell | Bash |

---

# 🔄 Automation Workflow

```text
Operator
     │
     ▼
Python Fabric Script
     │
     ▼
Passwordless SSH
     │
     ├──────────────┐
     ▼              ▼
web01            web02
     │              │
Install Apache  Install Apache
     │              │
Configure HTTPD Configure HTTPD
     │              │
Deploy Website  Deploy Website
     │              │
Start Service   Start Service
     ▼              ▼
Website Available
```

---

# 🏛️ Infrastructure

The project provisions a multi-node virtual environment using **Vagrant**.

| Host | Purpose |
|------|---------|
| scriptbox | Automation Controller |
| web01 | Apache Web Server |
| web02 | Apache Web Server |

---

# ⚙️ Automation Tasks

The Fabric automation script performs the following tasks remotely:

- Install Apache HTTP Server
- Configure Apache
- Enable HTTP Service
- Start Apache Service
- Download Website Files
- Package Website
- Deploy Website
- Verify Deployment

All operations are executed simultaneously across multiple servers.

---

# 🔐 Remote Execution

Secure remote management is achieved using

- Passwordless SSH Authentication
- SSH Key-based Login
- Hostname Resolution via `/etc/hosts`
- Remote Command Execution using Fabric

---

# 🚀 Key Features

- Infrastructure Provisioning with Vagrant
- Multi-node Linux Environment
- Python Fabric Automation
- Passwordless SSH Authentication
- Remote Command Execution
- Automated Apache Installation
- Website Deployment Automation
- Multi-server Orchestration
- Repeatable Infrastructure Deployment

---

# 📈 Key Learning Outcomes

Through this project, I gained hands-on experience with

- Python Fabric
- Infrastructure Automation
- Remote Server Administration
- Linux System Administration
- SSH Authentication
- Multi-node Orchestration
- Web Server Deployment
- Infrastructure Provisioning using Vagrant
- Automation Best Practices

---

# 🛠️ Challenges Faced

- Configuring Passwordless SSH Authentication
- Managing Hostname Resolution
- Debugging Remote Execution Errors
- Ensuring Consistent Server Configuration
- Automating Service Management
- Handling Multi-node Deployments




# 🔮 Future Improvements

- Configuration Management using Ansible
- CI/CD Integration
- Docker-based Deployment
- Kubernetes Deployment
- Infrastructure as Code with Terraform
- Centralized Logging
- Monitoring with Prometheus & Grafana

---

# 👨‍💻 Author

**Eranga Kavishanka**

- AWS Certified Cloud Practitioner (AWS CCP)
- Kubernetes and Cloud Native Associate (KCNA)
- Software Engineering Undergraduate
- DevOps | Cloud | Site Reliability Engineering (SRE)

---

## ⭐ If you found this project useful, consider giving it a Star!
