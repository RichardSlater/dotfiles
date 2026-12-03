# GitHub Copilot CLI

This role installs the official [`@github/copilot`](https://www.npmjs.com/package/@github/copilot) npm package at an exact version in the user's local prefix.

## Defaults

```yaml
copilot_cli_enabled: true
copilot_cli_package: "@github/copilot"
copilot_cli_version: "1.0.119"
copilot_cli_tarball_url: "https://registry.npmjs.org/@github/copilot/-/copilot-1.0.119.tgz"
copilot_cli_tarball_checksum: "sha512:d150e509e2c3906b3cd7dcb61caf0b91d80a135c9f52d3a906777c1322a5995b2a11378cc0065148ab789573832855ebc18ca9bd35a5c9bf9176d179ef77d3ae"
copilot_cli_install_prefix: "{{ ansible_facts['env'].HOME }}/.local"
copilot_cli_package_dir: "{{ copilot_cli_install_prefix }}/lib/node_modules/@github/copilot"
```

The role downloads the exact npm tarball and verifies its pinned SHA-512 digest before asking npm to install the local artifact. It deliberately does not use the floating `gh.io/copilot-install` script. The preceding `mise` role provisions the Node.js version pinned in `mise_node_version`. This role resolves that exact runtime with `mise where` and uses its bundled npm, not a system npm.

When upgrading, the role temporarily preserves both an existing `~/.local/bin/copilot` entry point and an npm package payload, verifies the new installation, then removes the recovery directory. If installation fails, it removes partial new files and restores both prior artifacts instead of using npm's `--force` option. Authentication remains an interactive Copilot operation after provisioning.
