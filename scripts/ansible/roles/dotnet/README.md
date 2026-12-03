# .NET SDK

Installs the selected Microsoft SDK tarball with mise's `http:dotnet` backend.
The role keeps the per-architecture SHA-512 pins in `defaults/main.yml`, stages
its configuration before downloading, and activates the SDK and `DOTNET_ROOT`
only after the installed executable reports the exact configured version.

The user play must run the mise role first. Unlike mise's default .NET
backend, this installation does not adopt or modify `~/.dotnet`. Keep
`~/.dotnet/tools` and other user data when retiring a legacy SDK.
