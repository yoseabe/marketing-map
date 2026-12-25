# Connect customer and transaction records

Connect orders through stable transaction identifiers. A refund needs to refer to the original purchase for net sales to reconcile.

Keep stable order identifiers when adjusting historic sales. One order can have multiple refunds, so attach adjustments to the original transaction and avoid counting a partial refund as the loss of the whole customer.

## Real-world example

Shopify lets a merchant issue full or partial refunds from an order record. The original order remains the reference for reconciling later adjustments with customer purchase history.

## Sources

- Shopify Help Center · Refunding orders | https://help.shopify.com/en/manual/fulfillment/managing-orders/refunding-orders

## Question

How would a partial refund be linked to the initial order?
