---
updatedAt: 2026-05-27T08:39:41.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# List All Order Items by Status

Use statuses query parameter to filter by order item status, and pagesize to limit number of items returned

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
    "/order-items": {
      "get": {
        "operationId": "ListOrderItems",
        "summary": "List All Order Items by Status",
        "description": "Use statuses query parameter to filter by order item status, and pagesize to limit number of items returned",
        "tags": [
          "Orders"
        ],
        "parameters": [
          {
            "in": "query",
            "name": "statuses",
            "schema": {
              "type": "string"
            },
            "description": "Available statuses: SENTTOSUPPLIER, ACCEPTEDBYSUPPLIER, PREPAREDFORPRINT, PRINTED, CUT, FINISHED, PACKED, SHIPPED, DELIVERED"
          },
          {
            "in": "query",
            "name": "pagesize",
            "schema": {
              "type": "integer"
            },
            "description": "Limit items returned"
          }
        ],
        "responses": {
          "200": {
            "description": "List of order items",
            "content": {
              "application/json": {
                "schema": {
                  "type": "array",
                  "items": {
                    "type": "object"
                  }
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