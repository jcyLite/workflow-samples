#!/usr/bin/env bash
# Expected rejections are test cases. Capture their status before printing.
set -u
export LC_ALL=C
check() {
    local label=$1 value=$2 want_star=$3 want_fixed=$4 star fixed
    printf '%s\n' "$value" | grep -x '[A-Za-z]*' >/dev/null
    star=$?
    # Bash matches the entire argument, including any embedded newlines.
    if [[ $value =~ ^[A-Za-z]+$ ]]; then fixed=0; else fixed=$?; fi
    printf '%-12s %s %s\n' "$label" "$star" "$fixed"
    [[ $star == "$want_star" && $fixed == "$want_fixed" ]] || exit 1
}
echo 'case         star whole'
check mixed Ada 0 0
check single Z 0 0
check empty '' 0 1
check space 'a b' 1 1
check digit a2 1 1
check multiline $'Ada\n4' 0 1
