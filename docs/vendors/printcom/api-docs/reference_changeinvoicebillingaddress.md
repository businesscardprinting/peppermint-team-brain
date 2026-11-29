---
updatedAt: 2026-10-13T14:09:13.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Change an invoice billing address

Queues a billing-address change for an invoice owned by the authenticated customer. A successful response means the change was accepted, not that the new invoice exists yet.

While the change runs, `billingAddressUpdateInProgress` on the invoice is true. When it finishes, `replacedBy` is the invoice number of the replacement invoice. Read the invoice list again to follow that progress.

The change is rejected when payment is pending, a change is already in progress, or the invoice has already been replaced.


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
    "/accounting/invoices/{invoiceNumber}/billing-address": {
      "put": {
        "tags": [
          "Invoices"
        ],
        "operationId": "ChangeInvoiceBillingAddress",
        "summary": "Change an invoice billing address",
        "description": "Queues a billing-address change for an invoice owned by the authenticated customer. A successful response means the change was accepted, not that the new invoice exists yet.\n\nWhile the change runs, `billingAddressUpdateInProgress` on the invoice is true. When it finishes, `replacedBy` is the invoice number of the replacement invoice. Read the invoice list again to follow that progress.\n\nThe change is rejected when payment is pending, a change is already in progress, or the invoice has already been replaced.\n",
        "parameters": [
          {
            "in": "path",
            "name": "invoiceNumber",
            "required": true,
            "schema": {
              "type": "string"
            },
            "description": "Invoice number."
          }
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/ChangeInvoiceBillingAddressRequest"
              },
              "examples": {
                "billingAddress": {
                  "summary": "New billing address",
                  "value": {
                    "billingAddress": {
                      "firstName": "Ada",
                      "lastName": "Lovelace",
                      "companyName": "Analytical Engines",
                      "email": "ada@example.com",
                      "telephone": "[phone removed]",
                      "fullstreet": "Example street",
                      "houseNumber": "1",
                      "postcode": "1012AB",
                      "city": "Amsterdam",
                      "country": "NL"
                    }
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Billing-address change queued."
          },
          "400": {
            "$ref": "#/components/responses/InvoiceBadRequest"
          },
          "403": {
            "$ref": "#/components/responses/InvoiceForbidden"
          },
          "404": {
            "$ref": "#/components/responses/InvoiceNotFound"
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
      "InvoiceBillingAddress": {
        "type": "object",
        "required": [
          "firstName",
          "lastName",
          "email",
          "telephone",
          "fullstreet",
          "postcode",
          "city",
          "country"
        ],
        "properties": {
          "firstName": {
            "type": "string",
            "minLength": 1
          },
          "lastName": {
            "type": "string",
            "minLength": 1
          },
          "companyName": {
            "type": "string",
            "nullable": true
          },
          "email": {
            "type": "string",
            "minLength": 1,
            "format": "email"
          },
          "telephone": {
            "type": "string",
            "minLength": 1
          },
          "vatNr": {
            "type": "string",
            "nullable": true,
            "description": "VAT number."
          },
          "fullstreet": {
            "type": "string",
            "minLength": 1,
            "description": "Street name."
          },
          "houseNumber": {
            "type": "string",
            "nullable": true
          },
          "extraAddressLine": {
            "type": "string",
            "nullable": true,
            "description": "Extra address line, for example a building name."
          },
          "postcode": {
            "type": "string",
            "minLength": 1
          },
          "city": {
            "type": "string",
            "minLength": 1
          },
          "country": {
            "type": "string",
            "minLength": 2,
            "maxLength": 2,
            "pattern": "^[A-Za-z]{2}$",
            "description": "ISO 3166-1 alpha-2 country code.",
            "example": "NL"
          }
        }
      },
      "ChangeInvoiceBillingAddressRequest": {
        "type": "object",
        "required": [
          "billingAddress"
        ],
        "properties": {
          "billingAddress": {
            "$ref": "#/components/schemas/InvoiceBillingAddress"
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
      "InvoiceBadRequest": {
        "description": "The billing address cannot be changed. The invoice is pending payment, a change is already in progress, or the invoice has already been replaced.",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/InvoiceError"
            }
          }
        }
      },
      "InvoiceForbidden": {
        "description": "The authenticated customer does not own this invoice.",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/InvoiceError"
            }
          }
        }
      },
      "InvoiceNotFound": {
        "description": "No invoice exists for this invoice number.",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/InvoiceError"
            }
          }
        }
      },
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