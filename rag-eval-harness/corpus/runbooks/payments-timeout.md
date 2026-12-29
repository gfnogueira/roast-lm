---
service: payments-api
severity: sev2
owner: payments-platform
---

# Payments API timeout on /charge

## Symptoms

The payments API returns 504 on POST /charge. Error rate on the
downstream gateway stays flat, which rules out the provider.

## First checks

1. Open the payments dashboard, look at p99 of /charge for the
   last 30 minutes. If p99 crossed 2000ms the pool is likely saturated.
2. Tail the payments-api logs for `pool_timeout`. A burst of
   `pool_timeout` without upstream 5xx means the DB connection pool
   is the bottleneck.
3. Check the connection count on the primary: anything above 180 is
   high for our pool size of 200.

## Mitigation

- Scale payments-api from 4 to 6 replicas.
- If the pool stays saturated, cut non critical background jobs for
  five minutes to free connections.
- Flip the circuit breaker for /refund so that retries do not pile
  on while /charge is recovering.

## Rollback

Scale back once p99 is below 800ms for ten minutes and the pool is
under 120.
