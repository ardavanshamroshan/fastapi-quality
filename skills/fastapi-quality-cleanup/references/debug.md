# Removing temporary instrumentation

A helper name alone cannot tell you whether a call is disposable. Trace its binding in the selected local source. Inspect code statically, without importing the application or installing a package. When the implementation is missing, record the uncertainty.

| Candidate | What could change if removed? |
| --- | --- |
| A local function named `dump` | It may serialize data or write a required output file. Check its callers and return value. |
| An imported helper used through an alias | An alias can hide an exception, early exit or change to the response type. |
| An apparently unused import | Module initialization can register callbacks or middleware. Check startup order and consumers. |
| A diagnostic call with a nontrivial argument | Removing the call can also remove a write, a coroutine or evaluation of a lazy iterator. |

For example, deleting `print(save_order(order))` also deletes the write. When the user requests removal of the output and the write is required, retain the standalone call and propose a test for the stored order. Compare response status, content type, return value and observable effects using synthetic data. Never copy real request data into a diagnostic or report.
