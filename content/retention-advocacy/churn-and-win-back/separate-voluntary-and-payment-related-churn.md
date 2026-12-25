# Separate voluntary and payment-related churn

Classify an explicit cancellation separately from an unpaid invoice. A declined card does not tell you whether the customer still values the service.

Record the initiating event as well as the final subscription status. Failed charges call for collection help while deliberate cancellations require a different conversation. Some payment failures resolve without a loss.

## Real-world example

Stripe provides separate workflows for recovering failed payments and for cancellations requested through its customer portal. The same end state can therefore be traced to two different paths.

## Sources

- Stripe · Revenue recovery tools | https://docs.stripe.com/billing/revenue-recovery
- Stripe · Customer portal cancellation page | https://docs.stripe.com/customer-management/cancellation-page

## Question

Which failed invoices should be analyzed separately from explicit cancellations?
