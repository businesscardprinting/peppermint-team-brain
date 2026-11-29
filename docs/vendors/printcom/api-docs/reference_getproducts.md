---
updatedAt: 2026-05-27T08:39:32.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# List of products

List of product descriptions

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
    "/products": {
      "get": {
        "tags": [
          "Products"
        ],
        "operationId": "getProducts",
        "summary": "List of products",
        "description": "List of product descriptions",
        "responses": {
          "200": {
            "description": "Status 200 Response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/getProducts200"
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
      "getProducts200": {
        "properties": {
          "items": {
            "properties": {
              "active": {
                "title": "active",
                "type": "object",
                "description": "Whether the product is active"
              },
              "sku": {
                "description": "Uniquely identifying sku",
                "title": "sku",
                "type": "string"
              },
              "createdAt": {
                "description": "UTC Date at which the product was created",
                "title": "createdAt",
                "type": "string"
              },
              "updatedAt": {
                "description": "UTC Date at which the product was updated",
                "title": "updatedAt",
                "type": "string"
              },
              "titlePlural": {
                "description": "Readable title for multiple products, e.g. Flyers",
                "title": "titlePlural",
                "type": "string"
              },
              "titleSingle": {
                "description": "Readable title for single product, e.g. Flyer",
                "title": "titleSingle",
                "type": "string"
              }
            },
            "required": [
              "active",
              "sku",
              "titlePlural",
              "titleSingle"
            ],
            "title": "items",
            "type": "object"
          }
        },
        "required": [
          "items"
        ],
        "type": "object"
      }
    }
  }
}
```