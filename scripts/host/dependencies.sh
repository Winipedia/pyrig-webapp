#!/usr/bin/env bash
set -o errexit -o nounset -o pipefail

sudo apt-get update
sudo apt-get upgrade --yes
sudo apt-get autoremove --purge --yes
sudo apt-get install --yes curl
sudo apt-get install --yes nftables
sudo apt-get install --yes podman
sudo apt-get install --yes rsync
sudo apt-get install --yes systemd

curl --location --silent --show-error --fail https://astral.sh/uv/install.sh | sh
export PATH="${HOME}/.local/bin:${PATH}"
uv tool upgrade --all
uv tool install podman-compose
