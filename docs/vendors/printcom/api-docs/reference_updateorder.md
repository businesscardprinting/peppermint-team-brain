---
updatedAt: 2026-05-27T08:39:32.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Update an order

Will update the order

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
    "/orders/{orderNumber}": {
      "put": {
        "operationId": "UpdateOrder",
        "summary": "Update an order",
        "description": "Will update the order",
        "parameters": [
          {
            "in": "path",
            "name": "orderNumber",
            "schema": {
              "type": "string"
            },
            "required": true,
            "description": "Reference to the order"
          }
        ],
        "tags": [
          "Orders"
        ],
        "responses": {
          "200": {
            "description": "Succesfully updated the order attributes",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/UpdateOrderRequest"
                }
              }
            }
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
      "UpdateOrderRequest": {
        "additionalProperties": false,
        "properties": {
          "customerReference": {
            "title": "Customer reference to the order",
            "type": "string"
          }
        }
      }
    }
  }
}
```