---
updatedAt: 2026-05-27T08:39:32.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Retrieve a product by SKU

Get specifics of a single Print.com product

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
    "/products/{sku}": {
      "get": {
        "tags": [
          "Products"
        ],
        "operationId": "getProduct",
        "summary": "Retrieve a product by SKU",
        "description": "Get specifics of a single Print.com product",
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
                  "$ref": "#/components/schemas/getProduct200"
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
      "getProduct200": {
        "properties": {
          "createdAt": {
            "description": "UTC ISO 8601 Date at which the product was created",
            "title": "createdAt",
            "type": "string"
          },
          "updatedAt": {
            "description": "UTC ISO 8601 Date at which the product was updated",
            "title": "updatedAt",
            "type": "string"
          },
          "bleed": {
            "title": "bleed",
            "type": "number"
          },
          "maxDesigns": {
            "description": "Maximum number of designs for digital or sublimation printing methods",
            "title": "maxDesigns",
            "type": "number"
          },
          "flexibleprintingmethod": {
            "description": "Enables auto/flexible printing method selection: - `true`: Evaluates all available printing methods and automatically selects the option with the lowest price - `false`: Uses the printing method specifically selected in options",
            "title": "flexibleprintingmethod",
            "type": "boolean"
          },
          "properties": {
            "description": "List of properties defining this product",
            "items": {
              "properties": {
                "locked": {
                  "description": "When true, this property is automatically set and ignored as input",
                  "title": "locked",
                  "type": "boolean"
                },
                "options": {
                  "description": "List of possible options for this property",
                  "items": {
                    "properties": {
                      "description": {
                        "description": "Readable extensive description for this option",
                        "title": "description",
                        "type": "string"
                      },
                      "height": {
                        "title": "height",
                        "type": "string"
                      },
                      "name": {
                        "description": "Readable name for this option",
                        "title": "name",
                        "type": "string"
                      },
                      "nullable": {
                        "description": "If true, when this option is chosen for the property, it can be omitted from requests",
                        "title": "nullable",
                        "type": "boolean"
                      },
                      "slug": {
                        "description": "Uniquely identifying slug for this option",
                        "title": "slug",
                        "type": "string"
                      },
                      "type": {
                        "description": "Only available for copies, specifies which printing method the amount of copies is for",
                        "title": "type",
                        "type": "string"
                      },
                      "width": {
                        "title": "width",
                        "type": "string"
                      }
                    },
                    "required": [
                      "name",
                      "nullable",
                      "slug"
                    ],
                    "type": "object"
                  },
                  "title": "options",
                  "type": "array"
                },
                "slug": {
                  "description": "Uniquely identifying slug for a property",
                  "title": "slug",
                  "type": "string"
                },
                "title": {
                  "description": "Radable title for this property",
                  "title": "title",
                  "type": "string"
                }
              },
              "required": [
                "locked",
                "options",
                "slug",
                "title"
              ],
              "type": "object"
            },
            "title": "properties",
            "type": "array"
          }
        },
        "required": [
          "properties"
        ],
        "type": "object"
      }
    }
  }
}
```