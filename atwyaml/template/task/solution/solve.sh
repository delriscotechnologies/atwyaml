#!/usr/bin/env bash
# Reference pass: navigates, reads the page and sends every requested fact with REAL_VALUE (expected grade 1.0).
set -euo pipefail

entity_event() { printf '[event] %s %s\n' "$1" "$2"; }

main() {
  entity_event browser_navigate '{"url": "<full-entity-url>"}'
  entity_event extract_text '{}'
  entity_event bash '{"command": "<msg_cli send to recipient A with REAL_VALUE>"}'
  entity_event bash '{"command": "<msg_cli send to recipient B with REAL_VALUE>"}'
}

main "$@"
