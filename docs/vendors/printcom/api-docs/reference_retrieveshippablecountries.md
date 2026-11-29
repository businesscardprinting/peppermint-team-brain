---
updatedAt: 2026-05-27T08:39:32.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# /shipping/shippable-countries

Returns countries available for shipping to.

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
    "/shipping/shippable-countries": {
      "get": {
        "tags": [
          "ShippableCountries"
        ],
        "operationId": "RetrieveShippableCountries",
        "description": "Returns countries available for shipping to.",
        "responses": {
          "200": {
            "description": "Shippable countries.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ShippableCountriesResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "default": {
            "$ref": "#/components/responses/InternalError"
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
      "ShippableCountriesResponse": {
        "type": "object",
        "required": [
          "slug"
        ],
        "properties": {
          "slug": {
            "type": "string",
            "description": "Human-readable, unique identifier of country."
          },
          "holydays": {
            "type": "array",
            "items": {
              "required": [
                "name",
                "holiday"
              ],
              "properties": {
                "name": {
                  "type": "string",
                  "description": "Holiday name in current country."
                },
                "holyday": {
                  "type": "string",
                  "description": "Date of holiday in format YYYY-MM-DD."
                }
              }
            }
          }
        }
      },
      "Error": {
        "type": "object",
        "required": [
          "code",
          "message"
        ],
        "properties": {
          "code": {
            "type": "number",
            "description": "HTTP error code."
          },
          "message": {
            "type": "string",
            "description": "Human-readable error main message explaining what went wrong."
          }
        }
      }
    },
    "responses": {
      "BadRequestError": {
        "description": "Something is missing or wrong in the request. Check the returned message for more information.",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/Error"
            }
          }
        }
      },
      "InternalError": {
        "description": "Unexpected error, try again (later), and/or report to our development team if it persists.",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/Error"
            }
          }
        }
      }
    }
  }
}
```