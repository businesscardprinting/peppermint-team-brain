---
updatedAt: 2026-06-05T08:26:48.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Get product workfiles

Get workfiles and overlays for a product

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
    "/products/{sku}/workfile": {
      "post": {
        "tags": [
          "Products"
        ],
        "operationId": "getProductWorkfiles",
        "summary": "Get product workfiles",
        "description": "Get workfiles and overlays for a product",
        "parameters": [
          {
            "in": "path",
            "name": "sku",
            "schema": {
              "type": "string",
              "example": "wine-packaging"
            },
            "required": true,
            "description": "Unique identifier of the product"
          }
        ],
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "options": {
                    "type": "object",
                    "description": "Selected product properties and options",
                    "additionalProperties": true,
                    "example": {
                      "punching": "ja",
                      "color": "none",
                      "packaging": "wine_box_90_mm",
                      "printingmethod": "digital",
                      "copies": 250,
                      "material": "400gr_sbd",
                      "printtype": "40",
                      "size": "winebox_75",
                      "urgency": "standard",
                      "filling_height": "31_mm_height",
                      "lock": "adhesive_strip",
                      "finish": "single_sided_gloss_lamination",
                      "creasing": "yes"
                    }
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Status 200 Response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/getWorkfiles200"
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
      "getWorkfiles200": {
        "properties": {
          "workfiles": {
            "type": "array",
            "items": {
              "type": "string",
              "description": "URL to a workfile",
              "example": "https://app.print.com/workfiles/wine-packaging/df2749c2-c1d6-4c17-9e84-892ec4b0a455.zip"
            }
          }
        },
        "required": [
          "workfiles"
        ],
        "type": "object"
      }
    }
  }
}
```