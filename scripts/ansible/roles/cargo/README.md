# cargo

Ansible role to install Rust CLI tools with `cargo install`. By default it installs `procs`; mise manages `fd` and `ripgrep`.

## Requirements

- Ansible 2.9 or newer
- A working Rust toolchain with Cargo already installed
- The user environment must be able to source `$HOME/.cargo/env`

## Role Variables

User-overridable variables from `defaults/main.yml`:

```yaml
cargo_packages:
  - name: procs
```

Each package entry can override the binary name used for verification when it differs from the crate name.

## Version Strategy

This role installs the latest available crate versions from crates.io. It does not pin crate versions today.

## Example Playbook

```yaml
- hosts: localhost
  roles:
    - cargo
```

Override the installed package set:

```yaml
- hosts: localhost
  vars:
    cargo_packages:
      - name: ripgrep
        binary: rg
      - name: zoxide
  roles:
    - cargo
```

## Notes

- The role verifies each installed binary by running `--version`.
- Idempotence and update behavior for `cargo install` are tracked as later hardening work.

## License

MIT
