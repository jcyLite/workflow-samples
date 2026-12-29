#!/usr/bin/env bash
# Synthetic test runner and log collector. Nothing is written to disk.
set -u
set +e
runner() { printf 'one result\n'; return "$1"; }
collector() { cat >/dev/null || return 99; return "$1"; }

check() {
  local mode=$1 left=$2 right=$3 expected=$4
  local -a result
  if [[ $mode == on ]]; then set -o pipefail; else set +o pipefail; fi
  runner "$left" | collector "$right"
  # Save both observations in one assignment. Even an echo would replace PIPESTATUS.
  result=( "$?" "${PIPESTATUS[@]}" )
  printf '%-3s  runner=%s  collector=%s  pipeline=%s\n' "$mode" "${result[1]}" "${result[2]}" "${result[0]}"
  [[ ${#result[@]} == 3 && ${result[0]} == "$expected" &&
     ${result[1]} == "$left" && ${result[2]} == "$right" ]] || exit 1
}

check off 7 0 0
check on  7 0 7
check on  0 9 9
check on  7 9 9
check on  0 0 0
