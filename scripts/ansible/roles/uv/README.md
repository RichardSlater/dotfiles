# uv tools

Installs the `uv_tools` packages configured in `group_vars/all.yml` using the
exact mise-managed uv version. The user play runs the mise role first. The
role does not install uv itself or replace existing uv tool environments.
