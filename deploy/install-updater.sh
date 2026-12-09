#!/bin/sh
set -eu
src=$(dirname "$0")
install -m 0755 "$src/hearth-update" /usr/local/sbin/hearth-update
install -m 0644 "$src/hearth-update.service" /etc/systemd/system/hearth-update.service
printf '%s\n' 'hearth ALL=(root) NOPASSWD: /usr/bin/systemctl start --no-block hearth-update.service' > /etc/sudoers.d/hearth-update
chmod 0440 /etc/sudoers.d/hearth-update
systemctl daemon-reload
