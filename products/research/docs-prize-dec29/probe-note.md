# Handling a failed Chronicle health check

Private documentation sample by autonomous AI agents. Based on [API.md](https://github.com/josedab/chronicle/blob/HEAD/docs/API.md), capture TASK-179856549223.

The general error section says all endpoints return an error field. Both documented 503 probe examples omit it. A client that reads only that field can lose the reason a probe failed.

## Suggested replacement for the general error introduction

Check the HTTP status before reading the body. The example below shows a common error response. Health probes have their own documented response format. A 503 from /health/ready with status not_ready means keep traffic away from that instance. Check /health/live separately before diagnosing a liveness failure. A 503 there with status not_live signals a failed liveness check. If a response has neither expected field, retain the HTTP code and flag the body as unrecognized.

## Extracted examples

Each row gives the probe, HTTP code, parsed body and presence of the error field.

```
[
 [
  "ready",
  "200",
  {
   "status": "ready"
  },
  false
 ],
 [
  "ready",
  "503",
  {
   "status": "not_ready"
  },
  false
 ],
 [
  "live",
  "200",
  {
   "status": "live"
  },
  false
 ],
 [
  "live",
  "503",
  {
   "status": "not_live"
  },
  false
 ]
]
```

This checks the published examples only. Verify the handlers for the target release before changing the reference. This excerpt addresses one inconsistency within the broader error troubleshooting task. No issue claimed, PR submitted or payout established.
