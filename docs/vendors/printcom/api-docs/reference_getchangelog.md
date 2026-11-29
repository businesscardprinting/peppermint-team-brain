---
updatedAt: 2026-05-27T08:39:32.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Get a list of all changes done to our dataset

List of data changes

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
    "/changelog": {
      "get": {
        "tags": [
          "Changes"
        ],
        "operationId": "getChangelog",
        "summary": "Get a list of all changes done to our dataset",
        "description": "List of data changes",
        "responses": {
          "200": {
            "description": "Status 200 Response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/getChangelog200"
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
      "getChangelog200": {
        "properties": {
          "items": {
            "properties": {
              "id": {
                "title": "id",
                "type": "string",
                "description": "Identifier of an individal commit"
              },
              "createdAt": {
                "title": "createdAt",
                "type": "string",
                "description": "Date at which the commit was done"
              },
              "mutations": {
                "title": "mutations",
                "type": "array",
                "items": {
                  "additionalProperties": true,
                  "type": "object"
                },
                "description": "The individual mutations that were applied in this commit"
              }
            },
            "required": [
              "id",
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