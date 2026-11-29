---
updatedAt: 2025-10-05T07:41:53.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Reducing costs

How to reduce the cost of shipping

## Combined shipping

We provide a discount when products can be shipped together. This discount will automaticly be calculated when placing your order. To receive the discount, you have to match the following conditions:

* The delivery and sender addresses of the products are identical
* The carrier and delivery date of the products are the same
* Have a total (combined) weight less than 15kg
* The products are produced at the same production location

## Extra addresses

When you want to deliver a single product to multiple destinations, it is recommended to place this single order and provide multiple addresses. For each extra address, a fee is charged for extra handling and packaging costs, but these are practically always lower than ordering separate products.

```
"shipments": [{
    "address": {
        "companyName": "Generic Designers",
        "firstName": "Thomas",
        "lastName": "Morley",
        "fullstreet": "Teugseweg 18a",
        "postcode": "7418AM",
        "city": "Deventer",
        "country": "NL",
        "telephone": "+31 88 751 1111",
        "email": "thomas@generic-designers.com"
    },
    "method": "DPD_B2C"
}, {
    "address": {
        "companyName": "Generic Designers",
        "firstName": "Hank",
        "lastName": "Jansen",
        "fullstreet": "Maagdenburgstraat 24",
        "postcode": "7421ZC",
        "city": "Deventer",
        "country": "NL",
        "telephone": "+31 88 751 1111",
        "email": "hank@generic-designers.com"
    },
    "method": "DPD_B2C"
}]
```

### Copies per address

Providing the amount of copies is optional and will be spread out among addresses.

```
{
    "options": {
        "copies: 1000
        ...
    },
    "shipments": [{
        "address": {
            "companyName": "Generic Designers",
            "firstName": "Thomas",
            "lastName": "Morley",
            "fullstreet": "Teugseweg 18a",
            "postcode": "7418AM",
            "city": "Deventer",
            "country": "NL",
            "telephone": "+31 88 751 1111",
            "email": "thomas@generic-designers.com"
        },
        "copies": 500,
        "method": "DPD_B2C"
    }, {
        "address": {
            "companyName": "Generic Designers",
            "firstName": "Hank",
            "lastName": "Jansen",
            "fullstreet": "Maagdenburgstraat 24",
            "postcode": "7421ZC",
            "city": "Deventer",
            "country": "NL",
            "telephone": "+31 88 751 1111",
            "email": "hank@generic-designers.com"
        },
        "copies": 500,
        "method": "DPD_B2C"
    }]
}

```