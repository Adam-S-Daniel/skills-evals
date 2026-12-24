# 0004. Make every signature traceable

- **Status:** Accepted
- **Date:** 2026-03-17

## Context

A contractor's laptop with the shared signing key on it was stolen. The key
could sign anything for any store, nobody could say what it had signed, and
replacing it meant a visit to every till.

## Decision

1. Every build signs with a key issued for that run, which expires after 15
   minutes. No build uses the shared signing key.
2. Every signature is appended to `/var/log/till-signatures.log` with the
   runner and the build's checksum.

## Consequences

A stolen host gives away 15 minutes of signing at most, and any signature can
be traced to a build. Builds now depend on the key service being up.

## Alternatives considered

Keeping the shared key in a hardware token was rejected: the build hosts are
virtual machines, with nowhere to plug one in.
