# Monitor failed workflows

Alert an owner when an expected sync stops. Reconcile missed orders before restarting messages that rely on purchase status.

Watch for missing records as well as explicit errors. Set an alert owner, retain identifiers for affected records and replay only the failed steps so customers do not receive duplicate messages.

## Real-world example

Shopify Flow provides a workflow-error trigger. A merchant can use it to initiate a response when another automation fails instead of waiting for an absent order or message to be noticed.

## Sources

- Shopify Help Center · Workflow error occurred | https://help.shopify.com/en/manual/shopify-flow/reference/triggers/workflow-error-occurred

## Question

How would a delayed purchase sync affect an abandoned-cart sequence?
