# Dependency refresh: 2026-12-03

This record supersedes the selections for the components below in the historical
[October refresh](ANSIBLE_DEPENDENCY_REFRESH_2026-10-15.md) and
[provisioning inputs](PROVISIONING_INPUTS.md). Operational pins and digests
remain in Ansible defaults and `group_vars/all.yml`.

| Component | Selection | Publisher evidence |
| --- | --- | --- |
| Go | 1.27.4 | [Official download manifest](https://go.dev/dl/?mode=json); Linux amd64 SHA-256 |
| mise | 2026.12.2 | [Release assets](https://github.com/jdx/mise/releases/tag/v2026.12.2); x64 and arm64 GitHub SHA-256 asset digests |
| Node, Bun, Python, pnpm | 26.14.0, 1.4.5, 3.14.10, 12.26.0 | [Node release index](https://nodejs.org/dist/index.json), [Bun releases](https://github.com/oven-sh/bun/releases), [pnpm registry](https://registry.npmjs.org/pnpm/latest); installed by mise |
| Copilot CLI | 1.0.119 | [npm metadata](https://registry.npmjs.org/@github%2fcopilot/1.0.119); SHA-512 `dist.integrity` |
| .NET SDK | 10.0.404 | [Microsoft release metadata](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json); x64 and arm64 SHA-512 |
| Oh My Posh | 33.4.2 | [Release assets](https://github.com/JanDeDobbeleer/oh-my-posh/releases/tag/v33.4.2); amd64 and arm64 GitHub SHA-256 asset digests |
| Oxlint | 1.96.0 | [Release assets](https://github.com/oxc-project/oxc/releases/tag/oxlint_v1.96.0); x64 and arm64 GitHub SHA-256 asset digests |
| PowerShell | 7.6.10 | [Release assets](https://github.com/PowerShell/PowerShell/releases/tag/v7.6.10); amd64 and arm64 GitHub SHA-256 asset digests |
| uv | 0.13.12 | [Release assets](https://github.com/astral-sh/uv/releases/tag/0.13.12); x64 GitHub SHA-256 asset digest |
| GitHub CLI, fzf, Neovim, Podman | 2.106.0, 0.75.0, 0.12.7, 6.2.1 | Official Git release tags resolved to immutable commits with `git ls-remote`; tag signatures were not independently verified in this refresh |
| CI Chezmoi | 2.74.2 | [Release assets](https://github.com/twpayne/chezmoi/releases/tag/v2.74.2); amd64 GitHub SHA-256 asset digest |
| CI actions | checkout 7.0.1, setup-python 7.1.0 | Official Git release tags resolved to immutable commits; these Node 24 actions require a compatible Actions runner |

Podman 6.2.0's [release notes](https://github.com/containers/podman/blob/v6.2.1/RELEASE_NOTES.md) require Go 1.26 or later; the configured Go satisfies that requirement. The existing Netavark and Aardvark-DNS 2.1.0 pins remain unchanged; the upgraded combination still requires a disposable-VM integration test before rollout. Metadata digests were checked, but this record does not claim that every binary was downloaded and hashed locally.
