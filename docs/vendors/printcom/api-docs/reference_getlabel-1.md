---
updatedAt: 2026-05-27T08:39:41.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Get label

Generates and returns a shipping label as a Base64-encoded image for the specified track title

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
    "/shipments/{trackTitle}/label": {
      "get": {
        "operationId": "GetLabel",
        "summary": "Get label",
        "description": "Generates and returns a shipping label as a Base64-encoded image for the specified track title",
        "tags": [
          "Shipping"
        ],
        "parameters": [
          {
            "in": "path",
            "name": "trackTitle",
            "schema": {
              "type": "string"
            },
            "required": true,
            "description": "Reference to track object"
          },
          {
            "in": "query",
            "name": "printerType",
            "schema": {
              "type": "string",
              "enum": [
                "PDF",
                "ZPL"
              ]
            },
            "required": true,
            "description": "Printer type"
          },
          {
            "in": "query",
            "name": "packageNumber",
            "schema": {
              "type": "number"
            },
            "required": true
          }
        ],
        "responses": {
          "200": {
            "description": "Label(s) in given PDF or ZPL",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/GetLabelResponseBody"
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
      "GetLabelResponseBody": {
        "type": "object",
        "properties": {
          "success": {
            "type": "boolean"
          },
          "labelsBase64": {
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