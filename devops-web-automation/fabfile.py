from fabric.api import *

def greetings(msg):
    print("Hello, {}".format(msg))


def systemInfo():
    print("Disk space")
    local("df -h")
    print("Memory info")
    local("free -m")
    print("system uptime")
    local("uptime")

def remote_exec():
    run("hostname")
    run("uptime")
    run("df -h")
    run("free -m")
    sudo("yum install wget unzip zip -y")
def web_setup(WEB_URL, DIRNAME):
    print("Install dependencies")
    sudo("yum install httpd wget unzip zip -y")

    print("Start and enable service")
    sudo("systemctl start httpd")
    sudo("systemctl enable httpd")

    print("Downloading website")
    local("wget -O website.zip %s" % WEB_URL)
    local("unzip -o website.zip")

    print("Preparing files")
    with lcd(DIRNAME):
        local("zip -r template.zip *")
        put("template.zip", "/tmp/template.zip")   # ✅ safer

    print("Deploying to server")
    sudo("rm -rf /var/www/html/*")
    sudo("cp /tmp/template.zip /var/www/html/")

    with cd("/var/www/html/"):
        sudo("unzip -o template.zip")

    sudo("systemctl restart httpd")

    print("Website setup is done")
