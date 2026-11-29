---
updatedAt: 2026-10-13T14:09:13.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# List invoices by payment status

Returns every invoice for the authenticated customer with the given payment status. This response is not paginated.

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
    "/accounting/invoices-by-status/{status}": {
      "get": {
        "tags": [
          "Invoices"
        ],
        "operationId": "GetInvoicesByStatus",
        "summary": "List invoices by payment status",
        "description": "Returns every invoice for the authenticated customer with the given payment status. This response is not paginated.",
        "parameters": [
          {
            "in": "path",
            "name": "status",
            "required": true,
            "schema": {
              "$ref": "#/components/schemas/InvoicePaymentStatus"
            },
            "description": "Payment status to filter on."
          }
        ],
        "responses": {
          "200": {
            "description": "Invoices with the requested payment status.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/InvoicesByStatus"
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
      "InvoicesByStatus": {
        "type": "object",
        "required": [
          "invoices"
        ],
        "properties": {
          "invoices": {
            "type": "array",
            "items": {
              "$ref": "#/components/schemas/Invoice"
            }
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