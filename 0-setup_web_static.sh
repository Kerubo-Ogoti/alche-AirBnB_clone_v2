#!/usr/bin/env bash
# Prepare the web servers for deployment of the web_static content.

apt-get update
apt-get install -y nginx

mkdir -p /data/web_static/releases/test
mkdir -p /data/web_static/releases
mkdir -p /data/web_static/shared

printf '<html>\n  <head>\n  </head>\n  <body>\n    Holberton School\n  </body>\n</html>\n' > /data/web_static/releases/test/index.html

rm -f /data/web_static/current
ln -s /data/web_static/releases/test/ /data/web_static/current

chown -R ubuntu:ubuntu /data/

if ! grep -q "location /hbnb_static/" /etc/nginx/sites-available/default; then
    printf '\n    location /hbnb_static/ {\n        alias /data/web_static/current/;\n    }\n' >> /etc/nginx/sites-available/default
fi

service nginx restart
exit 0
