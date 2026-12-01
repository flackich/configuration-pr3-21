#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
gh auth status
repository="flackich/configuration-pr3-21"
if ! gh repo view "$repository" >/dev/null 2>&1; then
    gh repo create "$repository" --public
fi
if ! git remote get-url origin >/dev/null 2>&1; then
    git remote add origin "https://github.com/$repository.git"
fi
for revision in $(git rev-list --reverse main); do
    git push origin "$revision:refs/heads/main"
done
