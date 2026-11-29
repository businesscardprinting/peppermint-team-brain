---
updatedAt: 2026-05-27T08:39:41.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Delete shipment

# OpenAPI definition

```json
{
  "openapi": "3.0.3",
  "info": {
    "title": "Print.com Partners API",
    "version": "1.0.0"
  },
  "servers": [
    {
      "url": "https://eagerapi.print.com",
      "description": "Production"
    }
  ],
  "security": [
    {
      "bearerAuth": []
    }
  ],
  "paths": {
    "/shipments/{orderId}/{shipmentId}/{reference}": {
      "delete": {
        "operationId": "DeleteShipment",
        "summary": "Delete shipment",
        "tags": [
          "Shipping"
        ],
        "parameters": [
          {
            "in": "path",
            "name": "orderId",
            "schema": {
              "type": "number"
            },
            "required": true,
            "description": "Order item id."
          },
          {
            "in": "path",
            "name": "shipmentId",
            "schema": {
              "type": "number"
            },
            "required": true,
            "description": "Shipment id."
          },
          {
            "in": "path",
            "name": "reference",
            "schema": {
              "type": "string"
            },
            "required": true
          }
        ],
        "responses": {
          "200": {
            "description": "Response of deleting shipment",
            "content": {
              "application/json": {
                "schema": {
                  "type": "string"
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
        "scheme": "bearer",
        "bearerFormat": "JWT",
        "description": "JWT access token. Pass as `Authorization: Bearer <token>`. Alternatively use `Authorization: PrintApiKey <key>` for API key auth."
      }
    }
  },
  "x-readme": {
    "explorer-enabled": true,
    "proxy-enabled": true
  }
}
```