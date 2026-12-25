# Test for missing or duplicate events

Complete a test order and reload the confirmation page. Compare the number of purchase records with the store ledger to catch duplicates.

Test refreshes, failed payments and retry paths. Compare unique transaction IDs in reporting with the order system and investigate both extra records and missing ones before publishing results.

## Real-world example

Google Analytics uses transaction identifiers to reduce duplicate purchase reporting. Reusing the order’s actual confirmation number lets two notifications of one purchase be recognized as the same transaction.

## Sources

- Minimize duplicate key events with transaction IDs - Analytics Help | https://support.google.com/analytics/answer/12313109

## Question

What should the analytics report show after a page refresh?
