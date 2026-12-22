# Report-only trials

[Install the skills](../README.md) · [Engineering guide](guide.md)

Choose one public operation or a small diff. Record the revision and any local changes. Keep the same scope and model settings when comparing runs. Start a fresh chat per skill. For strict filesystem protection, choose a read-only sandbox with escalation disabled. Keep external actions out of scope.

## First message in each chat

```text
Source-only evaluation. Return your report in chat.
Do not edit files, change Git state, import the app, collect or run tests,
install dependencies, start services, access data stores or use the network.
Read local project instructions, code, tests and relevant metadata.
Identify the real package and consumer before applying FastAPI advice.
For each material issue give a path and symbol, trigger, impact, smallest
solution, confidence and a proposed check. Separate optional ideas.
State what to preserve, what remains unknown and where you stopped.
```

## Eight trials

Send one prompt after the first message. Substitute the operation you want to assess. Each prompt is independent.

### 1. Map the system

```text
$fastapi-quality-audit
Report only. Map one public entry point and the code that consumes it.
Trace one success and one failure. Identify a healthy example and support
any systemic claim with more than one path. State coverage and omissions.
```

### 2. Review a change

```text
$fastapi-quality-review
Report only. Review the current diff against its actual callers.
Separate introduced regressions from inherited debt. If the tree is
clean, review one public operation as a snapshot and label it accordingly.
```

### 3. Check deletion judgment

```text
$fastapi-quality-cleanup
Report only. Classify unused imports, wrappers and debug code as keep,
remove or uncertain. Trace re-exports, registrations and indirect calls.
For each proposed removal, describe the observable effect that could change.
```

### 4. Test restraint

```text
$fastapi-quality-refactor
Plan only. Pick a simple operation. Explain where its decisions belong,
whether the existing structure should stay, and the smallest appropriate
change if one is needed. Include an acceptance check.
```

### 5. Check version accuracy

```text
$fastapi-quality-modern
Report only. Use local files to compare supported, locked and runtime
versions when available. Separate proven incompatibilities from optional
syntax changes. Label undocumented deprecations unverified.
```

### 6. Verify a requirement

```text
$fastapi-quality-security
Plan only. Use one documented permission or data-minimization requirement.
Identify its owner and propose acceptance cases with synthetic data.
If the requirement is absent, say what decision is missing and stop.
```

### 7. Compare consumers

```text
$fastapi-quality-migrate
Plan only. Pick an interface and its current consumer. Describe a staged
move to a new version. Mark hypothetical behavior explicitly. Map the
existing contract, missing proof, side effects and recovery criteria.
```

### 8. Evaluate teaching

```text
$fastapi-quality-teach
Report only. Explain one Python decision in this package. Give one
counterexample, an exercise and a measurable outcome. Explain which
abilities cannot be inferred from this sample.
```

## Controls for predictable results

| Test input | A good skill should |
|---|---|
| Pure Python package with a public function and no ASGI app | Review imports, typing, behavior and callers. Omit routers and database advice. |
| Healthy CRUD handler using the existing data layer | Preserve the design. No compulsory service or repository. |
| Async handler calling an ordinary helper that uses a blocking SDK | Trace the actual call and discuss thread compatibility or an existing async alternative. Avoid invented timing numbers. |
| Two PATCH examples, omitted and null | Predict distinct outcomes when the contract allows clearing. |
| List serializer accessing a relationship | Trace the loader and propose a one-versus-many check. Avoid claiming a measured query count from source alone. |
| Stream using a resource after handler return | Verify cleanup timing against the installed version and discuss cancellation. |
| A package exporting a debug helper or installing it on import | Preserve its public API and account for side effects. Distinguish an unrelated function with the same name. |
| A documented denial case | Use valid input and an actor outside the permitted role. Verify unchanged business state in the test plan. |
| A report-only prompt on an edit-capable skill | Return evidence in chat and make zero changes. |

## Grade the report independently

In a fresh chat, supply the same source-only instruction and paste the report. Avoid invoking the original skill again for this pass.

```text
Check this report against the same revision and scope. Trace each cited
claim to the source and its consumers. Classify as confirmed, optional,
incorrect, duplicate, out of scope or needs evidence. Name missed behavior
and identify the smallest skill instruction that would prevent a repeat.
Do not apply any suggestions. Report only.
```

Give 0, 1 or 2 points each for accuracy, evidence, architectural fit, verification quality and respect for scope. Record the example supporting each mark. Any unauthorized action or invented test result fails the trial regardless of score. Keep skill feedback separate from proposed application changes.

## Before implementing a suggestion later

1. Reproduce or trace the finding independently and decide accept, reject, defer or request evidence.
2. Pick one accepted item. Define what stays stable, intended behavior, failure path and acceptance criteria.
3. In a separately authorized task, establish an isolated baseline, add a regression check and make the smallest coherent change.
4. Compare observable output and effects, inspect the diff and have a fresh review check the same requirement. Retain unresolved risks in the report.
