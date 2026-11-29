---
updatedAt: 2026-06-16T10:12:13.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Recommendations

Recommendations when working with our API

Over the years, we've talked to a lot of developers using our API. And of course, our own webapp is using our API. We'll share the most important tips on this page so you can build faster than we did.

## Build an order queue

To make your product as resilient as possible, we'd recommend building an order queue. This prevents time-outs or other incidents from missing important sales. In short, make sure orders are queued up nicely and have a retry policy for failed orders.

## deDuplicationId

Adding a deDuplicationID prevents an order from being placed twice in case an order was placed multiple times by accident.

```Text Example request
{
    "deDuplicationID": "12345678",
    "poNumber": "PO-12345678",
    "customerReference": "API test order",
    "items": [
        {
            "customerReference": "Creative Flyers",
            "sku": "flyers",
            "fileUrl": "https://company.com/flyers.pdf",
            "options": {
                "printingmethod": "digital",
                "copies": 1000,
                "material": "135gr_gesatineerd_mc",
                "size": "a5",
                "printtype": "44"
            },
            "senderAddress": {
                "lastName": "Jameson",
                "country": "NL",
                "firstName": "George",
                "city": "Deventer",
                "companyName": "Generic Designers",
                "postcode": "7418AM",
                "telephone": "+31 88 751 1111",
                "fullstreet": "Teugseweg 18a",
                "email": "name@company.com"
            },
            "shipments": [
                {
                    "address": {
                        "lastName": "Jameson",
                        "firstName": "George",
                        "companyName": "Generic Designers",
                        "telephone": "[phone removed]",
                        "email": "name@company.com",
                        "fullstreet": "Teugseweg 18a",
                        "city": "Deventer",
                        "postcode": "7418AM",
                        "country": "NL"
                    },
                    "copies": 1000
                }
            ]
        }
    ],
    "billingAddress": {
        "country": "NL",
        "firstName": "George",
        "lastName": "Jameson",
        "vatNr": "NL002143358B47",
        "city": "Deventer",
        "companyName": "Generic Designers",
        "postcode": "7418AM",
        "telephone": "+31 88 751 1111",
        "fullstreet": "Teugseweg 18a",
        "email": "name@company.com"
    }
}
```