---
updatedAt: 2026-05-27T08:39:32.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Get accessories for a product

List of accessories for a product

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
    "/accessories/{sku}": {
      "get": {
        "tags": [
          "Products"
        ],
        "operationId": "getProductAccessories",
        "summary": "Get accessories for a product",
        "description": "List of accessories for a product",
        "parameters": [
          {
            "in": "path",
            "name": "sku",
            "schema": {
              "type": "string"
            },
            "required": true,
            "description": "Unique identifier of the product"
          }
        ],
        "responses": {
          "200": {
            "description": "Status 200 Response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/getProductAccessories200"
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
      "getProductAccessories200": {
        "properties": {
          "configuration": {
            "title": "configuration",
            "type": "object",
            "description": "Configuration of the accessory"
          },
          "createdAt": {
            "title": "createdAt",
            "type": "number",
            "description": "Date at which the accessory was created"
          },
          "accessoryName": {
            "title": "accessoryName",
            "type": "string",
            "description": "Name of the accessory"
          },
          "id": {
            "title": "id",
            "type": "string",
            "description": "Identifier of the accessory"
          },
          "sku": {
            "title": "sku",
            "type": "string",
            "description": "Product sku of the accessory"
          }
        },
        "required": [
          "id",
          "sku",
          "accessoryName",
          "configuration"
        ]
      }
    }
  }
}
```