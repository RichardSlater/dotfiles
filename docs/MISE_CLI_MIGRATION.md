# Moving the Ansible CLI installs to mise

From `scripts/ansible`, run the unprivileged provisioning tasks, then apply
Chezmoi and open fresh Bash and Zsh sessions:

```sh
ansible-playbook -i inventory/hosts.yml playbook.yml \
  --tags mise,dotnet,uv_tools -e ansible_become=false
chezmoi apply
```

Check that `command -v` and `mise which` select the new copies before retiring
old ones. Check `fzf --bash`, `fzf --zsh`, the prompt, `pre-commit --version`,
`specify --help`, and `printf 'key: 42\n' | yq -r .key` (expected `42`). The
`pypi:yq` pin preserves the Python CLI used by Debian's `yq` package. Test
Neovim startup, a .NET SDK build, PowerShell profiles/modules, and assistant
CLI login state before final cleanup. To explicitly run the existing LazyVim
sync after the migration, include the `neovim` tag.

## Retire the old installs once, after verification

- **User-local:** Save `~/.local/bin/{uv,uvx,oxlint,copilot,agy}` and the
  old `~/.local/lib/node_modules/@github/copilot` payload to a backup directory
  outside `PATH`, if those files belong to the old roles. Preserve uv tool
  environments and assistant CLI configuration and credentials. Retire the
  legacy .NET SDK payload only; preserve `~/.dotnet/tools` and user data.
- **Cargo:** Save the old binaries and Cargo's installation metadata for
  rollback, then run `cargo uninstall ripgrep fd-find zoxide du-dust gping
  tree-sitter-cli`. Leave `procs` and rustup installed.

For the privileged cleanup, preview the standalone playbook from
`scripts/ansible`, then review the reported paths and package list before
running it for real:

```sh
ansible-playbook -i inventory/hosts.yml cleanup-mise.yml --check
ansible-playbook -i inventory/hosts.yml cleanup-mise.yml \
  --ask-become-pass -e mise_cleanup_confirm=true
```

Use `-v` to list every path in the preview. Run as the mise user, not as root;
the playbook escalates only for removal and archival. It checks that the mise
replacements resolve, rejects unrelated APT removals, and does not purge package
configuration. Source-installed files are moved to the reported directory
under `/var/backups`, preserving their original path layout. Restore files
from there or reinstall the Debian packages if rollback is needed. Neovim
files not listed in the CMake manifest are left alone; if the runtime contains
unlisted files, the playbook stops for manual review. The old Neovim build
checkout is retained as the source of the manifest.

`yamllint` stays on APT: removing it would remove the distribution's
`ansible-lint` on the reviewed host.

Keep `/usr/local/go` for the privileged Podman build. mise owns developer Go,
not the build toolchain used by that system role. Nothing here changes tmux,
terminfo, zsh, Podman, Tailscale, or WSL provisioning.

Repeat the tagged provisioning command and check that it reports no changes.
Use `type -a` in fresh shells to check for remaining copies rather than
assuming the first `PATH` entry is the only one.
