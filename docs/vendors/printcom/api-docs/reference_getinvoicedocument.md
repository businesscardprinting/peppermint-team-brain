---
updatedAt: 2026-10-13T14:09:13.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Download an invoice PDF

Returns the PDF of an invoice owned by the authenticated customer. The PDF is base64-encoded.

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
    "/accounting/invoices/{invoiceNumber}": {
      "get": {
        "tags": [
          "Invoices"
        ],
        "operationId": "GetInvoiceDocument",
        "summary": "Download an invoice PDF",
        "description": "Returns the PDF of an invoice owned by the authenticated customer. The PDF is base64-encoded.",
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
        "responses": {
          "200": {
            "description": "Invoice PDF.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/InvoiceDocument"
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
      "InvoiceDocument": {
        "type": "object",
        "required": [
          "pdf",
          "filename"
        ],
        "properties": {
          "pdf": {
            "type": "string",
            "format": "byte",
            "description": "Invoice PDF, base64-encoded."
          },
          "filename": {
            "type": "string",
            "description": "Suggested filename, `{invoiceNumber}.pdf`.",
            "example": "INV-1001.pdf"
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