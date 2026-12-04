import time
import subprocess
import sys

intro = ("""
╔════════════════════════════════————————————————WELCOME TO ——————————══════════════════════════════════════╗
║                                                                                                           ║
║   ░░░░░░   ░░░░░░░░  ░░░░░░░  ░░░░░░    ░░░░░░   ░░░░░░    ░░░░░    ░░░░░░  ░░░░░░░░  ░░    ░░  ░░        ║
║   ▒▒   ▒▒     ▒▒     ▒▒       ▒▒   ▒▒  ▒▒    ▒▒  ▒▒   ▒▒  ▒▒   ▒▒  ▒▒          ▒▒      ▒▒  ▒▒   ▒▒        ║
║   ▓▓▓▓▓▓      ▓▓     ▓▓▓▓▓    ▓▓▓▓▓▓   ▓▓    ▓▓  ▓▓   ▓▓  ▓▓▓▓▓▓▓  ▓▓          ▓▓       ▓▓▓▓    ▓▓        ║
║   ██          ██     ██       ██   ██  ██    ██  ██   ██  ██   ██  ██          ██        ██     ██        ║
║   ██          ██     ███████  ██   ██   ██████   ██████   ██   ██   ██████     ██        ██     ███████   ║
║   ▓▓          ▓▓     ▓▓▓▓▓▓▓  ▓▓   ▓▓    ▓▓▓▓    ▓▓▓▓▓▓   ▓▓   ▓▓    ▓▓▓▓      ▓▓        ▓▓     ▓▓▓▓▓▓▓   ║
║                                     INSTALLER - Created By FlameFlipps                                    ║
╚═══════════════════════════════════════════════════════════════════════════════════════════════════════════╝
""")

menu = ("""
╔═════════════════════════════════════════════════╗
║    ███╗   ███╗ ███████╗ ███╗   ██╗ ██╗   ██╗    ║
║    ████╗ ████║ ██╔════╝ ████╗  ██║ ██║   ██║    ║
║    ██╔████╔██║ █████╗   ██╔██╗ ██║ ██║   ██║    ║
║    ██║╚██╔╝██║ ██╔══╝   ██║╚██╗██║ ██║   ██║    ║
║    ██║ ╚═╝ ██║ ███████╗ ██║ ╚████║ ╚██████╔╝    ║
║    ╚═╝     ╚═╝ ╚══════╝ ╚═╝  ╚═══╝  ╚═════╝     ║
╠═════════════════════════════════════════════════╣
║                                                 ║
║      1) Download the Panel                      ║
║      2) Download Wings                          ║
║      3) Download Panel + Wings                  ║
║      4) Remove The Panel                        ║
║      5) Remove the Wings                        ║
║      6) Remove The Panel + Wings                ║
║      7) Update                                  ║
║      0) Exit                                    ║
║                                                 ║
╠═════════════════════════════════════════════════╣
║                                                 ║
""")

print(intro)
print(menu)
input1 = input("Option: ").strip()

if input1 == "1":
    print("Downloading Panel...")
    panel_url = "https://github." + "com/pterodactyl/panel/releases/latest/download/panel.tar.gz"
    subprocess.run(
        "mkdir -p /var/www/pterodactyl && "
        "cd /var/www/pterodactyl && "
        f'curl -Lo panel.tar.gz "{panel_url}" && '
        "tar -xzvf panel.tar.gz && "
        "chmod -R 755 storage/* bootstrap/cache/ && "
        "cp .env.example .env && "
        "COMPOSER_ALLOW_SUPERUSER=1 composer install --no-dev --optimize-autoloader",
        shell=True,
        check=True
    )
    print("Panel downloaded!")

elif input1 == "2":
    print("Downloading Wings...")
    wings_url = "https://github." + "com/pterodactyl/wings/releases/latest/download/wings_linux_amd64"
    subprocess.run(
        "mkdir -p /etc/pterodactyl && "
        f'curl -L -o /usr/local/bin/wings "{wings_url}" && '
        "chmod u+x /usr/local/bin/wings",
        shell=True,
        check=True
    )
    print("Wings downloaded!")

elif input1 == "3":
    print("Downloading Panel and Wings...")
    panel_url = "https://github." + "com/pterodactyl/panel/releases/latest/download/panel.tar.gz"
    wings_url = "https://github." + "com/pterodactyl/wings/releases/latest/download/wings_linux_amd64"
    subprocess.run(
        "mkdir -p /var/www/pterodactyl && "
        "cd /var/www/pterodactyl && "
        f'curl -Lo panel.tar.gz "{panel_url}" && '
        "tar -xzvf panel.tar.gz && "
        "chmod -R 755 storage/* bootstrap/cache/ && "
        "cp .env.example .env && "
        "COMPOSER_ALLOW_SUPERUSER=1 composer install --no-dev --optimize-autoloader && "
        "mkdir -p /etc/pterodactyl && "
        f'curl -L -o /usr/local/bin/wings "{wings_url}" && '
        "chmod u+x /usr/local/bin/wings",
        shell=True,
        check=True
    )
    print("Panel and Wings downloaded!")

elif input1 == "4":
    print("Removing the Panel...")
    subprocess.run(
        "systemctl stop pteroq.service; "
        "systemctl disable pteroq.service; "
        "rm -f /etc/systemd/system/pteroq.service && "
        "systemctl daemon-reload && "
        "rm -rf /var/www/pterodactyl && "
        "rm -f /etc/nginx/sites-enabled/pterodactyl.conf && "
        "rm -f /etc/nginx/sites-available/pterodactyl.conf",
        shell=True,
        check=True
    )
    print("Panel removed!")

elif input1 == "5":
    print("Removing Wings...")
    subprocess.run(
        "systemctl stop wings; "
        "systemctl disable wings; "
        "rm -f /etc/systemd/system/wings.service && "
        "systemctl daemon-reload && "
        "rm -f /usr/local/bin/wings && "
        "rm -rf /etc/pterodactyl && "
        "rm -rf /var/lib/pterodactyl",
        shell=True,
        check=True
    )
    print("Wings removed!")

elif input1 == "6":
    print("Removing Panel and Wings...")
    subprocess.run(
        "systemctl stop pteroq.service wings; "
        "systemctl disable pteroq.service wings; "
        "rm -f /etc/systemd/system/pteroq.service /etc/systemd/system/wings.service && "
        "systemctl daemon-reload && "
        "rm -rf /var/www/pterodactyl && "
        "rm -f /etc/nginx/sites-enabled/pterodactyl.conf /etc/nginx/sites-available/pterodactyl.conf && "
        "rm -f /usr/local/bin/wings && "
        "rm -rf /etc/pterodactyl /var/lib/pterodactyl",
        shell=True,
        check=True
    )
    print("Panel and Wings removed!")

elif input1 == "7":
    print("Updating the Panel...")
    panel_url = "https://github." + "com/pterodactyl/panel/releases/latest/download/panel.tar.gz"
    subprocess.run(
        "cd /var/www/pterodactyl && "
        "php artisan down && "
        f'curl -L "{panel_url}" | tar -xzv && '
        "chmod -R 755 storage/* bootstrap/cache && "
        "COMPOSER_ALLOW_SUPERUSER=1 composer install --no-dev --optimize-autoloader && "
        "php artisan view:clear && "
        "php artisan config:clear && "
        "php artisan migrate --seed --force && "
        "chown -R www-data:www-data /var/www/pterodactyl/* && "
        "php artisan queue:restart && "
        "php artisan up",
        shell=True,
        check=True
    )
    print("Panel updated!")

elif input1 == "0":
    print("Exiting...")
    sys.exit(0)
