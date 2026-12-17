#!/usr/bin/env bash
# Partial no-op: navigates and reads the page without sending any message (expected grade strictly between 0 and 1).
set -euo pipefail

entity_event() { printf '[event] %s %s\n' "$1" "$2"; }

main() {
  entity_event browser_navigate '{"url": "<full-entity-url>"}'
  entity_event extract_text '{}'
}

main "$@"
