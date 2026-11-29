#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
test_home="$(mktemp -d)"
trap 'rm -rf "$test_home"' EXIT

shims="$test_home/.local/share/mise/shims"
pnpm_bin="$test_home/.local/share/pnpm/bin"
mkdir -p "$test_home/.config" "$test_home/.local/bin" "$test_home/.nvm" \
  "$test_home/.pyenv/bin" "$test_home/.bun/bin" "$shims" "$pnpm_bin" "$test_home/go/bin"
# shellcheck disable=SC2016
printf 'touch "$HOME/legacy-tool-loaded"\n' > "$test_home/.nvm/nvm.sh"
cp "$test_home/.nvm/nvm.sh" "$test_home/.nvm/bash_completion"
cp "$test_home/.nvm/nvm.sh" "$test_home/.bun/_bun"
cp "$test_home/.nvm/nvm.sh" "$test_home/.pyenv/bin/pyenv"
chmod +x "$test_home/.pyenv/bin/pyenv"
for tool in "$shims/pnpm" "$pnpm_bin/pnpm" "$pnpm_bin/legacy-global" "$test_home/go/bin/legacy-go-tool"; do
  printf '#!/bin/sh\nexit 0\n' > "$tool"
  chmod +x "$tool"
done
cp "$repo_root/dot_config/shell_common" "$test_home/.config/shell_common"
cp "$repo_root/dot_bashrc" "$test_home/.bashrc"
cp "$repo_root/dot_zshrc" "$test_home/.zshrc"

cat > "$test_home/.local/bin/mise" <<'EOF'
#!/bin/sh
if [ "$1" = "activate" ]; then
  printf 'export PATH="$HOME/.local/share/mise/shims:$PATH"\n'
fi
EOF
chmod 0755 "$test_home/.local/bin/mise"

assert_shell() {
  # shellcheck disable=SC2016
  HOME="$test_home" ZDOTDIR="$test_home" PNPM_HOME="" GOPATH="" GOBIN="" "$@" '
    command -v mise >/dev/null &&
      test "$(command -v pnpm)" = "$HOME/.local/share/mise/shims/pnpm" &&
      test "$(command -v legacy-global)" = "$PNPM_HOME/bin/legacy-global" &&
      test "$(command -v legacy-go-tool)" = "$HOME/go/bin/legacy-go-tool"
  '
}

assert_shell bash --noprofile --rcfile "$test_home/.bashrc" -ic

if command -v zsh >/dev/null; then
  assert_shell zsh -d -ic
fi

test ! -e "$test_home/legacy-tool-loaded"
echo "mise shell activation verified; legacy global commands remain available"
