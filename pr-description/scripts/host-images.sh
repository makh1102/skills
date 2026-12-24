#!/usr/bin/env bash
# Push images to a pr-assets/<id> branch and print their URLs.
# Leaves the current branch, index and working files untouched.
# Usage: host-images.sh <id> <image>...
set -euo pipefail

if [ $# -lt 2 ]; then
  echo "Usage: host-images.sh <id> <image>..." >&2
  exit 1
fi

id=$1
shift
remote=${REMOTE:-origin}
branch="pr-assets/$id"
repo_url=$(gh repo view "$(git remote get-url "$remote")" --json url -q .url)

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export GIT_INDEX_FILE="$tmp/index"

existing=$(git ls-remote "$remote" "refs/heads/$branch" | cut -f1)
if [ -n "$existing" ]; then
  git fetch -q "$remote" "refs/heads/$branch"
  git read-tree "$existing"
fi

for image in "$@"; do
  blob=$(git hash-object -w --no-filters -- "$image")
  git update-index --add --cacheinfo "100644,$blob,$(basename "$image")"
done

tree=$(git write-tree)
commit=$(git commit-tree "$tree" ${existing:+-p "$existing"} -m "PR images for $id")
git push -q "$remote" "$commit:refs/heads/$branch"

for image in "$@"; do
  name=$(basename "$image")
  echo "$repo_url/blob/$branch/${name// /%20}?raw=true"
done
