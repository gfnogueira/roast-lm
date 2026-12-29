---
service: postgres-primary
severity: sev1
owner: data-platform
---

# Promote the standby when the primary is unhealthy

## Pre flight

Confirm the primary is actually down. A read timeout is not enough.
Check that the health endpoint on the primary has been failing for
at least 60 seconds and that the standby reports replay lag under
five seconds.

## Promotion

1. Freeze writes at the application layer by flipping the readonly
   feature flag for every service that writes to the database.
2. On the standby, run `pg_ctl promote`. Wait for the server to
   accept writes.
3. Update the DNS record so the write endpoint points at the former
   standby. TTL is 30 seconds.
4. Flip the readonly flag back off once the DNS change has
   propagated across the fleet.

## After the failover

- Open a ticket to rebuild a new standby. The cluster is at reduced
  redundancy until that work lands.
- Keep an eye on replication lag between the new primary and the
  new standby for the next two hours.
