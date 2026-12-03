#!/usr/bin/env python3
"""Check offline coupling of release versions, artifact URLs, hashes and Git refs.

Publisher authenticity must be checked separately; see the dated refresh record.
Requires PyYAML, which is also required by Ansible.
"""
from pathlib import Path
import re
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1]
ERRORS = []


def load(path):
    return yaml.safe_load((ROOT / path).read_text(encoding="utf-8"))


def check(condition, message):
    if not condition:
        ERRORS.append(message)


def checksum(value, algorithm, label):
    length = {"sha256": 64, "sha512": 128}[algorithm]
    check(
        isinstance(value, str)
        and re.fullmatch(rf"{algorithm}:[0-9a-f]{{{length}}}", value) is not None,
        f"{label}: expected a full {algorithm} checksum",
    )


def artifact(value, expected_url, algorithm, label):
    check(value["url"] == expected_url, f"{label}: artifact URL/version mismatch")
    checksum(value["checksum"], algorithm, label)


def defaults(role):
    return load(f"roles/{role}/defaults/main.yml")


def main():
    shared = load("group_vars/all.yml")
    check(
        re.fullmatch(r"[0-9a-f]{64}", shared["go_checksum"]) is not None,
        "Go: expected the official archive's full SHA-256",
    )
    for arch, suffix in {"x86_64": "x64", "aarch64": "arm64"}.items():
        version = shared["mise_version"]
        artifact(
            shared["mise_artifacts"][arch],
            f"https://github.com/jdx/mise/releases/download/v{version}/mise-v{version}-linux-{suffix}",
            "sha256",
            f"mise {arch}",
        )

        dotnet = defaults("dotnet")
        version = dotnet["dotnet_sdk_version"]
        artifact(
            dotnet["dotnet_artifacts"][arch],
            f"https://builds.dotnet.microsoft.com/dotnet/Sdk/{version}/dotnet-sdk-{version}-linux-{suffix}.tar.gz",
            "sha512",
            f".NET {arch}",
        )

    for name, version in shared["mise_tool_versions"].items():
        if name not in {"node", "pnpm", "go"}:
            check(re.fullmatch(r"[0-9]+(?:\.[0-9]+){1,3}", version), f"mise {name}: expected an exact version")

    checksum(defaults("tmux")["tmux_checksum"], "sha256", "tmux")

    check(
        re.fullmatch(r"[0-9a-f]{40}", defaults("podman")["podman_ref"]) is not None,
        "Podman: expected a full immutable commit",
    )

    podman_tasks = load("roles/podman/tasks/main.yml")
    clone = next(task for task in podman_tasks if task["name"] == "Clone Podman repository")
    check(clone["git"]["version"] == "{{ podman_ref }}", "Podman: checkout must use the immutable ref")

    if ERRORS:
        print("\n".join(ERRORS))
        return 1
    print("PASS: dependency artifact URLs, checksum formats and immutable refs are consistent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
