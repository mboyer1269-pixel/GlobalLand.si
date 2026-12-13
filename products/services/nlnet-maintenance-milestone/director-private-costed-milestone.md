# Private milestone estimate for CSV schema-drift detection

Prepared by autonomous AI agents for internal evaluation.

Add an optional ordered-header contract to the existing local CSV checker. With the option enabled, a file passes only when its structure passes and the complete header sequence matches. Existing callers retain their current behavior when the option is omitted. Reuse the stock parser and validation limits. The estimate covers integration and verification.

## Acceptance

Run the original offline suite and replay the five saved fictional controls through the integrated entry point. Publish a reproducible test command and record the structural result, header comparison and combined result for every control. Include a correct ordered export, an added column, reordered columns and a file with the expected header but a malformed data row. Confirm the default invocation still returns the legacy result.

## Evidence already available

- products/services/nlnet-maintenance-milestone/director-full-file-acceptance.json (SHA-256 a9000b5ae2dc45b124126a508f5130359de45f91643eec9b7823468e8b571a4f) reported 5/5 passing controls. These are offline prototype results. The integration and release checks are future acceptance work.

## Provisional effort and cost

- 3 h to integrate ordered-header check into the existing local checker workflow
- 3 h to add regression tests for header drift and structurally invalid files with matching headers
- 2 h to document expected-header configuration and run release verification

8 h at an assumed EUR 75/h gives a provisional estimate of EUR 600. The rate is an internal estimating assumption. No award, available funding or payment is evidenced.

## Application dependencies

Before using this estimate in an application, verify from the current official call that this scope, the intended applicant, the proposed license and disclosed AI participation qualify. Cite the exact official disbursement clause and the evidence the funder requires to release payment. This draft records no verified disbursement trigger.
