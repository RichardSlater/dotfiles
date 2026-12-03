# Ansible Layout

This directory provisions the Linux and WSL environment. It does not own dotfiles.

If a change belongs in `.bashrc`, `.zshrc`, Neovim config, or PowerShell profile content, make that change in the Chezmoi source tree instead of patching the rendered file from Ansible. In particular, the `mise` role installs the verified user-local binary only; Chezmoi-managed `dot_bashrc` and `dot_zshrc` run `mise activate` so new supported shell sessions receive the mise shims path.

## Entry points

- `playbook.yml` is the main orchestration file.
- `requirements.yml` pins external Galaxy roles and collections.
- `inventory/hosts.yml` defines a local `localhost` target with `/usr/bin/python3`.
- `private_executable_exec.sh` bootstraps Ansible in an isolated user-local Python environment, installs Galaxy requirements, and runs the playbook. It validates the Ansible module imports before use to avoid mixed distro/pip installations.
- `roles/preflight/` fails early when the host is outside the supported OS/package-manager/command baseline.

## Play ordering

The current playbook runs in a simple sequence:

1. Debug host facts.
2. Run preflight checks for supported OS family, package manager, essential commands, and build disk space.
3. Update the base Debian or Ubuntu system with a recovery block.
4. Run system roles with `become: true`.
5. Run user roles without privilege escalation.
6. Sync LazyVim plugins if Neovim is present.
7. Run final user cleanup roles.

## Role categories

System setup roles:

- `packages`
- `geerlingguy.go`
- `tmux`
- `zsh`
- `wsl`
- `podman`

User setup roles:

- `rootless-networking`
- `mise` (provisions pinned developer runtimes and user CLI tools)
- `pnpm` (optional global packages through mise)
- `hurricanehrndz.rustup`
- `cargo` (retains `procs`)
- `uv` (provisions `uv_tools` through mise-managed uv)
- `speckit`
- `dotnet`
- `container-cleanup`

## Migrating to mise

Run user provisioning, apply the Chezmoi shell files, and start a fresh login
session. Bash and Zsh activate mise automatically. Check with
`mise which node` and `node --version`. The migration does not remove
existing nvm installations or copy their global npm packages. Reinstall the
packages you still need under mise. For projects that relied on `.nvmrc`,
declare Node.js in the project's `mise.toml` or
[enable mise's `.nvmrc` support](https://mise.jdx.dev/lang/node.html#nvmrc-support).

Bash and Zsh also pick up the pinned Bun, Python, pnpm, and Go tools from
mise. The default Python drop-in enables `.python-version`; if you already
set `idiomatic_version_file_enable_tools` in your main mise config, add
`python` to that list. System Python is unchanged. The `uv` and `speckit`
roles use the mise-managed `uv` while keeping the existing uv tool environment.
Existing pnpm global commands remain on PATH behind mise. The separate
system Go install stays available to the privileged Podman build; interactive
shells no longer add its bin directory.

See [CLI cutover and cleanup](../../docs/MISE_CLI_MIGRATION.md) for a
non-privileged provisioning command, smoke tests, exceptions, and the
one-time removal of old installs.

## Privilege boundaries

- Package manager operations, system package installs, and machine-wide tooling happen in `become: true` plays.
- User-local tools and per-user runtime setup happen without `become`.
- Keep those boundaries clear when adding roles or moving tasks.

## External dependencies

Pinned Galaxy roles and collections currently include:

- `geerlingguy.go`
- `hurricanehrndz.rustup`
- `ansible.posix 2.2.2`
- `community.general 13.5.0` (requires ansible-core >=2.18)

The reviewed versions, artifact checksums, immutable source commits, supported
architectures, and integrity exceptions for direct provisioning inputs are in
[`../../docs/PROVISIONING_INPUTS.md`](../../docs/PROVISIONING_INPUTS.md).
The latest version refresh and publisher verification sources are recorded in
[`../../docs/ANSIBLE_DEPENDENCY_REFRESH_2026-10-15.md`](../../docs/ANSIBLE_DEPENDENCY_REFRESH_2026-10-15.md).

## Variable guidance

Repository-wide provisioning inputs now live in `group_vars/all.yml`, including package lists, Go settings, and `uv_tools`. Keep role-specific defaults in `defaults/main.yml`.

See `ROLE_VARIABLES.md` for the current role-variable inventory and version strategy notes for the Phase 3 cleanup targets.

When extending the current layout:

- keep shared provisioning inputs centralized instead of duplicating them across roles,
- prefer `defaults/main.yml` for user-overridable role values,
- keep internal constants in `vars/main.yml` only when they should not be overridden.

## Validation

Use the narrowest check that matches your change:

```sh
cd scripts/ansible
ansible-galaxy install -r requirements.yml
ansible-playbook playbook.yml --syntax-check
```

For broader verification, run the repository Docker test tasks for syntax and full apply.

## Role conventions

See `../../docs/ANSIBLE_ROLE_TEMPLATE.md` for the preferred role shape, version-check flow, architecture mapping pattern, and build-from-source checklist introduced during the hardening pass.
