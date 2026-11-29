# pnpm global packages

The preceding `mise` role installs the exact pnpm version pinned in
`group_vars/all.yml`. This role only installs optional user-level global
packages, using that pnpm and the pinned Node.js via `mise exec`.

- `pnpm_global_packages`: optional package/version specs, defaults to `[]`.
- `pnpm_home`: existing `PNPM_HOME` or `~/.local/share/pnpm`.

Provisioning does not delete the previous pnpm install, package store, or global
commands. Chezmoi keeps the global command directories on PATH behind mise.
