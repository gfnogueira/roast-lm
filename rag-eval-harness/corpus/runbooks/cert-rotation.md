---
service: ingress-tls
severity: sev3
owner: platform-edge
---

# Rotate the ingress TLS certificate

Certificates renew automatically through cert-manager. This runbook
covers the case where the automatic renewal has not landed and the
certificate has less than seven days to expiry.

## Steps

1. List certificates close to expiry: `kubectl get certificate -A`
   and filter by the `NOT AFTER` column.
2. For each stale certificate, trigger a manual renewal with
   `cmctl renew <name> -n <namespace>`.
3. Watch the Certificate resource reach `Ready: True` within
   two minutes. If not, inspect the Order and the Challenge
   resources for the failing step.

## Common failures

- DNS01 challenge stalling means the Route53 token is missing or
  does not have the right zone permissions. Rotate the IAM key for
  cert-manager and re apply.
- HTTP01 challenge stalling almost always means the ingress class
  is not matching the Challenge solver. Check the ingressClassName
  on the Certificate resource.

## Verification

Hit the ingress with `openssl s_client -connect <host>:443 -servername <host>`
and confirm the new certificate shows up with a fresh issue date.
