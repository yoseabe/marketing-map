# Maintain customer records

Decide which system owns each record. Use a consistent customer identifier to avoid treating an email change as a new buyer.

Document the matching rule before merging records. Shared addresses and changed company domains can create false matches or duplicates. Preserve a stable internal identifier for updates between systems.

## Real-world example

HubSpot uses email addresses to deduplicate contacts and company domains to deduplicate companies. Those two object types require different matching decisions during an import.

## Sources

- Deduplicate records in HubSpot | https://knowledge.hubspot.com/records/deduplication-of-records

## Question

Which record should win when a shop and mailing platform disagree on customer status?
