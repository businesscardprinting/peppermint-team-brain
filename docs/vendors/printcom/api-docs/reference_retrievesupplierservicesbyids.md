---
updatedAt: 2026-05-27T08:39:32.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# /suppliers/{id}

Returns supplier services available for a supplier.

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
    "/suppliers/{id}": {
      "get": {
        "tags": [
          "SupplierServices"
        ],
        "operationId": "RetrieveSupplierServicesByIds",
        "description": "Returns supplier services available for a supplier.",
        "parameters": [
          {
            "in": "path",
            "required": true,
            "name": "id",
            "schema": {
              "type": "string",
              "description": "supplier's id"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Supplier information",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SuppliersResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "default": {
            "$ref": "#/components/responses/InternalError"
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
      "ItemStatus": {
        "type": "string",
        "description": "Order item status.",
        "enum": [
          "ACCEPTEDBYSUPPLIER",
          "CANCELEDBYSUPPLIER",
          "CANCELEDBYUSER",
          "CUT",
          "DELIVERED",
          "DESIGNADDED",
          "DESIGNCONFIRMED",
          "DESIGNREJECTED",
          "DESIGNWARNING",
          "DRAFT",
          "FINISHED",
          "INTRANSIT",
          "MANUALCHECK",
          "ERROR",
          "WAITINGFORPAYMENT",
          "ORDERRECEIVED",
          "PACKED",
          "POSSIBLYDELAYED",
          "PREPAREDFORPRINT",
          "PRINTED",
          "QUALITYAPPROVED",
          "QUALITYREJECTED",
          "READYFORPRODUCTION",
          "REFUSEDBYSUPPLIER",
          "RETURNED",
          "RETURNREQUESTED",
          "SENTTOSUPPLIER",
          "SHIPPED"
        ]
      },
      "Error": {
        "type": "object",
        "required": [
          "code",
          "message"
        ],
        "properties": {
          "code": {
            "type": "number",
            "description": "HTTP error code."
          },
          "message": {
            "type": "string",
            "description": "Human-readable error main message explaining what went wrong."
          }
        }
      },
      "SuppliersResponse": {
        "type": "object",
        "required": [
          "id",
          "country"
        ],
        "properties": {
          "id": {
            "type": "string",
            "description": "The supplier's id"
          },
          "country": {
            "type": "string",
            "description": "The country where the production location of the supplier is based"
          },
          "canUpdateShippingBefore": {
            "type": "object",
            "description": "Update shipping before it reach a defined status service",
            "required": [
              "status"
            ],
            "properties": {
              "status": {
                "$ref": "#/components/schemas/ItemStatus"
              }
            }
          },
          "singleShipmentOnly": {
            "type": "boolean",
            "description": "If true, the supplier requires the entire order to be shipped in one delivery to a single address."
          }
        }
      }
    },
    "responses": {
      "BadRequestError": {
        "description": "Something is missing or wrong in the request. Check the returned message for more information.",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/Error"
            }
          }
        }
      },
      "InternalError": {
        "description": "Unexpected error, try again (later), and/or report to our development team if it persists.",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/Error"
            }
          }
        }
      }
    }
  }
}
```