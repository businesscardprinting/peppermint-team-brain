---
updatedAt: 2026-10-13T14:09:13.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# List invoices

Returns invoices for the authenticated customer, newest first.

Omit `query` to page through invoices. `limit` defaults to 20. When `hasMore` is true, request the next page with `lastInvoiceDate` (Unix timestamp in milliseconds of the last invoice's `date`) and `lastInvoiceNumber` together.

Set `query` to an invoice number or an order number to search. Search ignores the cursor and returns `hasMore: false`.


# OpenAPI definition

```json
{
  "openapi": "3.0.3",
  "info": {
    "version": "1.0.0",
    "title": "Print.com API",
    "description": "API for working with Print.com",
    "license": {
      "name": "MIT"
    },
    "contact": {
      "name": "API Support",
      "url": "https://developer.print.com/support",
      "email": "support@example.com"
    }
  },
  "servers": [
    {
      "url": "https://api.print.com",
      "description": "Production"
    },
    {
      "url": "https://api.stg.print.com",
      "description": "Staging"
    }
  ],
  "security": [
    {
      "bearerAuth": []
    }
  ],
  "paths": {
    "/accounting/invoices": {
      "get": {
        "tags": [
          "Invoices"
        ],
        "operationId": "GetInvoices",
        "summary": "List invoices",
        "description": "Returns invoices for the authenticated customer, newest first.\n\nOmit `query` to page through invoices. `limit` defaults to 20. When `hasMore` is true, request the next page with `lastInvoiceDate` (Unix timestamp in milliseconds of the last invoice's `date`) and `lastInvoiceNumber` together.\n\nSet `query` to an invoice number or an order number to search. Search ignores the cursor and returns `hasMore: false`.\n",
        "parameters": [
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "integer",
              "default": 20,
              "minimum": 1
            },
            "description": "Maximum number of invoices to return. Defaults to 20."
          },
          {
            "in": "query",
            "name": "lastInvoiceDate",
            "schema": {
              "type": "integer"
            },
            "description": "Unix timestamp in milliseconds of the last invoice on the previous page. Required together with lastInvoiceNumber."
          },
          {
            "in": "query",
            "name": "lastInvoiceNumber",
            "schema": {
              "type": "string"
            },
            "description": "Invoice number of the last invoice on the previous page. Required together with lastInvoiceDate."
          },
          {
            "in": "query",
            "name": "query",
            "schema": {
              "type": "string"
            },
            "description": "Invoice number or order number to search for."
          }
        ],
        "responses": {
          "200": {
            "description": "Invoices for the authenticated customer.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/InvoiceList"
                },
                "examples": {
                  "page": {
                    "summary": "First page",
                    "value": {
                      "invoices": [
                        {
                          "invoiceNumber": "INV-1001",
                          "orderNumber": "5678",
                          "totalAmount": 121,
                          "date": "2026-03-01T00:00:00.000Z",
                          "paymentDueDate": "2026-03-15T00:00:00.000Z",
                          "status": "open",
                          "type": "salesInvoice",
                          "customerReference": "PO-44",
                          "currency": "EUR",
                          "billingAddressUpdateInProgress": false,
                          "_links": {
                            "documentUrl": "https://api.print.com/accounting/invoices/INV-1001",
                            "paymentUrl": "https://example.com/payments/checkout-link?params=encrypted"
                          }
                        }
                      ],
                      "hasMore": true
                    }
                  }
                }
              }
            }
          },
          "default": {
            "$ref": "#/components/responses/InvoiceInternalError"
          }
        }
      }
    }
  },
  "components": {
    "securitySchemes": {
      "bearerAuth": {
        "type": "http",
        "description": "Authentication requires a valid JWT, which can be obtained as a result of calling the login endpoint.",
        "scheme": "bearer",
        "bearerFormat": "JWT"
      }
    },
    "schemas": {
      "InvoicePaymentStatus": {
        "type": "string",
        "description": "Payment status of the invoice.",
        "enum": [
          "open",
          "pending",
          "paid"
        ]
      },
      "InvoiceType": {
        "type": "string",
        "description": "salesInvoice when the total is zero or positive, creditInvoice when the total is negative.",
        "enum": [
          "salesInvoice",
          "creditInvoice"
        ]
      },
      "InvoiceLinks": {
        "type": "object",
        "required": [
          "documentUrl"
        ],
        "properties": {
          "documentUrl": {
            "type": "string",
            "format": "uri",
            "description": "URL of GET /accounting/invoices/{invoiceNumber} for this invoice."
          },
          "paymentUrl": {
            "type": "string",
            "format": "uri",
            "description": "Checkout link. Present only while status is open."
          }
        }
      },
      "Invoice": {
        "type": "object",
        "required": [
          "invoiceNumber",
          "totalAmount",
          "date",
          "paymentDueDate",
          "status",
          "type",
          "currency",
          "billingAddressUpdateInProgress",
          "_links"
        ],
        "properties": {
          "invoiceNumber": {
            "type": "string",
            "description": "Invoice number."
          },
          "orderNumber": {
            "type": "string",
            "description": "Order number this invoice belongs to."
          },
          "totalAmount": {
            "type": "number",
            "description": "Invoice total. Negative for a credit invoice."
          },
          "date": {
            "type": "string",
            "format": "date-time",
            "description": "Invoice date."
          },
          "paymentDueDate": {
            "type": "string",
            "format": "date-time",
            "description": "Date the payment is due."
          },
          "status": {
            "$ref": "#/components/schemas/InvoicePaymentStatus"
          },
          "type": {
            "$ref": "#/components/schemas/InvoiceType"
          },
          "customerReference": {
            "type": "string",
            "description": "Customer reference stored on the order."
          },
          "currency": {
            "type": "string",
            "description": "ISO 4217 currency code. EUR when the invoice has no currency set.",
            "example": "EUR"
          },
          "billingAddressUpdateInProgress": {
            "type": "boolean",
            "description": "True while a billing-address change for this invoice is still being processed."
          },
          "replacedBy": {
            "type": "string",
            "description": "Invoice number of the replacement invoice, after a billing-address change has completed."
          },
          "_links": {
            "$ref": "#/components/schemas/InvoiceLinks"
          }
        }
      },
      "InvoiceList": {
        "type": "object",
        "required": [
          "invoices",
          "hasMore"
        ],
        "properties": {
          "invoices": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/Invoice"
            }
          },
          "hasMore": {
            "type": "boolean",
            "description": "True when another page is available. Pass the date and invoice number of the last item as lastInvoiceDate and lastInvoiceNumber."
          }
        }
      },
      "InvoiceError": {
        "type": "object",
        "properties": {
          "requestId": {
            "type": "string",
            "description": "Identifier of the failed request."
          },
          "errorType": {
            "type": "string"
          },
          "errorMessage": {
            "type": "string",
            "description": "Human-readable message. HTTP errors are prefixed with the status code, for example `[404] Invoice INV-1001 not found`."
          }
        }
      }
    },
    "responses": {
      "InvoiceInternalError": {
        "description": "Unexpected error. Try again later.",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/InvoiceError"
            }
          }
        }
      }
    }
  }
}
```