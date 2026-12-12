#!/usr/bin/env bash
set -uo pipefail
export LC_ALL=C
unset CDPATH

if [[ $# != 2 || ( $1 != visible && $1 != all ) ]]; then
    printf 'Usage: %s {visible|all} CANDIDATE_DIR\n' "$0" >&2
    exit 1
fi

tests_dir=$(cd -- "$(dirname -- "$0")" && pwd) || exit 1
candidate_dir=$(cd -- "$2" && pwd) || exit 1
suites=(visible)
if [[ $1 == all ]]; then
    suites+=(hidden)
fi

cases=()
for suite in "${suites[@]}"; do
    if ! mapfile -t names <"$tests_dir/$suite/cases.txt" || (( ${#names[@]} == 0 )); then
        printf 'FAIL %s/suite (no cases found)\n' "$suite"
        exit 1
    fi
    for name in "${names[@]}"; do
        if [[ ! $name =~ ^[a-z][a-z0-9-]*$ || " ${cases[*]} " == *" $suite/$name "* ]]; then
            printf 'FAIL %s/suite (invalid or duplicate case ID)\n' "$suite"
            exit 1
        fi
        cases+=("$suite/$name")
    done
done

scratch=$(mktemp -d) || exit 1
trap 'rm -f -- "$scratch/part.stl" "$scratch/render.log" "$scratch/case.log"
      rmdir -- "$scratch"' EXIT

if ! timeout 300s openscad -o "$scratch/part.stl" "$candidate_dir/part.scad" \
    >"$scratch/render.log" 2>&1 || [[ ! -s $scratch/part.stl ]]; then
    for case_id in "${cases[@]}"; do
        printf 'FAIL %s (render failed)\n' "$case_id"
    done
    cat "$scratch/render.log" >&2
    exit 1
fi

status=0
for case_id in "${cases[@]}"; do
    if timeout 60s python3 -I "$tests_dir/visible/check.py" "$scratch/part.stl" \
        "$tests_dir/$case_id.case" >"$scratch/case.log" 2>&1 &&
        grep -qx CASE_COMPLETE "$scratch/case.log"; then
        printf 'PASS %s\n' "$case_id"
    else
        printf 'FAIL %s\n' "$case_id"
        cat "$scratch/case.log" >&2
        status=1
    fi
done
exit "$status"
