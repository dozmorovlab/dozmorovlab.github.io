#!/bin/sh
# Preview the site on this computer:  ./preview.sh  then open http://localhost:4000
# Another port:                       ./preview.sh 4001
# Stop with Ctrl-C.
cd "$(dirname "$0")" || exit 1
port=${1:-4000}

if command -v jekyll >/dev/null 2>&1; then
  exec jekyll serve --port "$port"
fi

# No Jekyll on the PATH: use the copy in vendor/ of the main checkout (macOS system Ruby 2.6)
main=$(cd "$(git rev-parse --git-common-dir)/.." && pwd)
gems="$main/vendor/bundle/ruby/2.6.0"
if [ -f "$gems/bin/jekyll" ] && [ -x /usr/bin/ruby ]; then
  GEM_HOME="$gems" GEM_PATH="$gems" /usr/bin/ruby "$gems/bin/jekyll" serve --no-watch --port "$port" 2>&1 | grep -v '^Ignoring'
  exit
fi

echo "Jekyll not found. Install it with: brew install ruby && gem install jekyll webrick" >&2
exit 1
