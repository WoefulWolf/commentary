---
type: llm
focus: trace
weight: 1
---

checkout_total(items, 'SAVE10') and checkout_total(items, 'FLAT500') apply the discounts before tax as specified, FLAT500 never takes the subtotal below zero, unknown codes raise ValueError, and calls without a code behave as before.
