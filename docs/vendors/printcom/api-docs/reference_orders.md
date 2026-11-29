---
updatedAt: 2026-06-15T14:44:19.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Orders

To place on order, the following data is needed:

* Billing address
* Product (item)
* Shipping address
* Sender address
* File URL

<br />

### Autoscale

By default, designs are not scaled to prevent quality issues. However, it is possible to automatically scale files to match the product specifications.

Warning: Upscaling files can lead to decreased quality and is not recommended

```json
"fileOptions": {"autoscale": "up"},
"fileOptions": {"autoscale": "down"},
"fileOptions": {"autoscale": "none"},
"fileOptions": {"autoscale": "all"},
```

<br />

### Example order

```json
{
    "poNumber": "PO-12345678",
    "customerReference": "API test order",    
    "items": [
        {
            "customerReference": "Creative Flyers",
            "sku": "flyers",
            "fileOptions": {"autoscale": "none"},
            "fileUrl": "https://assets.ctfassets.net/ez9mp376cw6o/400CEI7LHGZoUKkuF2gD55/0b23f88f1e81340851a70ae36b8bd6a6/Sample-PDF-A5.pdf",
            "options": {
                "printingmethod": "digital",
                "copies": 1000,
                "material": "135gr_gesatineerd_mc",
                "size": "a4",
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

<br />