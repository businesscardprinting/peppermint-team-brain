---
updatedAt: 2026-05-27T08:39:41.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Accept or Reject an Order Item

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
    "/order-items/{orderItemNumber}": {
      "post": {
        "operationId": "UpdateOrderItemStatus",
        "summary": "Accept or Reject an Order Item",
        "tags": [
          "Orders"
        ],
        "parameters": [
          {
            "in": "path",
            "name": "orderItemNumber",
            "schema": {
              "type": "string"
            },
            "required": true
          }
        ],
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "status": {
                    "type": "string",
                    "enum": [
                      "ACCEPTEDBYSUPPLIER",
                      "REFUSEDBYSUPPLIER"
                    ]
                  },
                  "comment": {
                    "type": "string"
                  }
                },
                "required": [
                  "status"
                ]
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Status updated"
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