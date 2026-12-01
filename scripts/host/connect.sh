#!/usr/bin/env bash
set -o errexit -o nounset -o pipefail

: "${SSH_HOST:?}"
: "${SSH_KNOWN_HOSTS:?}"
: "${SSH_PRIVATE_KEY:?}"
: "${SSH_USER:?}"

ssh_target="${SSH_USER}@${SSH_HOST}"

run() {
  ssh -T -i "${SSH_PRIVATE_KEY}" -o StrictHostKeyChecking=yes -o UserKnownHostsFile="${SSH_KNOWN_HOSTS}" "${ssh_target}" bash <<<"$1"
}

run_file() {
  run "$(<"$1")"
}

project_run() {
  run "cd pyrig-webapp && $1"
}

sync() {
  rsync --archive --relative --delete --rsh="ssh -i ${SSH_PRIVATE_KEY} -o StrictHostKeyChecking=yes -o UserKnownHostsFile=${SSH_KNOWN_HOSTS}" -- "${@:2}" "${ssh_target}:$1"
}

project_sync() {
  sync "pyrig-webapp/" "$@"
}
