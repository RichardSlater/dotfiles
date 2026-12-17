# Ansible dependency refresh: 2026-12-17

Selections were reviewed at approximately 16:00 UTC; stable releases must be at
least seven days old unless an applicable CVSS >= 7 security fix warrants an
earlier release. This record supersedes the operational selections in the
[previous refresh](ANSIBLE_DEPENDENCY_REFRESH_2026-12-03.md).

- Go 1.27.5 fixes several vulnerabilities in 1.27.4, including CVE-2026-97048
  and CVE-2026-97050 (CVSS 7.5). It was released 2026-12-08 and satisfies the
  normal waiting period. The amd64 checksum comes from the [Go download
  manifest](https://go.dev/dl/?mode=json).
- Python 3.15.3 and .NET SDK 11.0.101 implement the requested major-version
  transitions. .NET archive SHA-512 values are from [Microsoft's 11.0 release
  metadata](https://builds.dotnet.microsoft.com/dotnet/release-metadata/11.0/releases.json).
  .NET 11 is STS, not LTS. The roles only remove older mise-managed Python and
  mise-managed .NET 10 after their respective replacements verify; they do not
  remove OS packages or other installations. Projects pinned to removed Python
  or .NET versions may need migration or a separate install.
- mise 2026.12.6 and tmux 3.8a artifact SHA-256 values come from their
  [mise](https://github.com/jdx/mise/releases/tag/v2026.12.6) and
  [tmux](https://github.com/tmux/tmux/releases/tag/3.8a) release metadata.
  The mise Linux x64 binary was downloaded and its SHA-256 verified; the other
  artifacts were checked against publisher metadata but not downloaded.
- The remaining exact tool versions are recorded in `group_vars/all.yml`.
  Release dates were checked against publisher GitHub releases, the Node release
  index, npm metadata and Python package metadata. Antigravity CLI 1.5.28's
  [release feed](https://github.com/google-antigravity/antigravity-cli/releases.atom)
  reports an update on 2026-12-10 at 07:34 UTC; later versions were too recent.
- `community.general` 14.1.0 requires ansible-core >=2.19. Unpinned apt, Cargo,
  uv and other installations remain outside this bounded refresh, and are not
  guaranteed to satisfy the seven-day waiting period. A comprehensive CVSS
  review of every newer release was not completed, so additional security
  exceptions may exist.

The configured Python is not necessarily the interpreter used by Ansible.
Ansible's Python compatibility must be checked independently; existing CI notes
record incompatibility between ansible-core 2.21.5 and Python 3.15. No host
provisioning or destructive cleanup is performed by this record.
