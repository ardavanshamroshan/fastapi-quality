# Defensive implementation and acceptance criteria

Choose only the requested requirement. Derive decisions from approved rules, contracts and tests. Use synthetic actors and isolated resources. Never include real tokens, private payloads or environment values in a report.

| Required outcome | Appropriate owner | Evidence |
|---|---|---|
| Only approved course editors may edit a draft | Existing identity dependency and course-level policy. Reuse the same decision for equivalent worker or CLI mutations with the agreed actor. | Exercise an assigned and unassigned editor with otherwise valid data. Confirm the documented response and no unintended mutation or delivery on denial. Retain required audit records. |
| A caller may update a display name | Use approved writable fields. Derive account and role from trusted state. Keep the output contract independent of the storage entity. | Check stored state and the exact response, including nested fields. Validate errors separately with an authorized actor. |
| Preserve an existing identity provider | Use its supported validation library and trusted settings for accepted algorithms, issuer, audience, lifetime and required claims. Keep identity, resource scope and state transitions distinct. | Use provider test fixtures to prove agreed acceptance and rejection outcomes. Avoid live credentials. |
| Protect private media | Enforce agreed content, size, private storage and retrieval rules. Manage incomplete writes and bounded streaming. | Use a disposable store. Check normal retrieval, refusal per policy, cancellation and cleanup. |
| Browser and API clients retain required controls | Preserve approved origins, cookie and CSRF rules, trusted proxy settings, rate policy and documentation access. A public schema may be intentional. CORS does not enforce record permissions. | Verify the approved client matrix, relevant headers and response shapes with middleware active. |
| Operational output excludes private data | Use limited structured context and sanitized errors. Keep temporary dumps out of deployed handlers. | Assert synthetic markers are absent from captured logs, validation output and normal responses, while correlation fields remain. |
| Apply an approved package correction | Follow published fixed versions, support matrix and project lock policy. | Compare affected dependencies and rerun the relevant isolated behavior checks. Distinguish a source change from rollout. |
