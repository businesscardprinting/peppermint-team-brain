---
updatedAt: 2026-05-27T08:39:41.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Post Service Levels

Retrieve a list of available service levels based on order item and shipment.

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
    "/order-items/service-levels": {
      "post": {
        "operationId": "PostServiceLevels",
        "summary": "Post Service Levels",
        "description": "Retrieve a list of available service levels based on order item and shipment.",
        "tags": [
          "Orders"
        ],
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/PostServiceLevelsRequestBody"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Returns a list of available service levels.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/PostServiceLevelsResponseBody"
                }
              }
            }
          }
        }
      }
    }
  },
  "components": {
    "schemas": {
      "PostServiceLevelsRequestBody": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "orderItem",
          "shipment"
        ],
        "properties": {
          "orderItem": {
            "type": "object"
          },
          "shipment": {
            "type": "object"
          }
        }
      },
      "PostServiceLevelsResponseBody": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "preferred": {
            "type": "array",
            "items": {
              "type": "string"
            }
          },
          "other": {
            "type": "array",
            "items": {
              "type": "string"
            }
          }
        }
      }
    },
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