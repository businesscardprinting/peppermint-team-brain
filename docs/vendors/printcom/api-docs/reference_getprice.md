---
updatedAt: 2026-05-27T08:39:32.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Calculate the product price

Will calculate the price of a product using sku and options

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
    "/products/{sku}/price": {
      "post": {
        "tags": [
          "Products"
        ],
        "operationId": "getPrice",
        "summary": "Calculate the product price",
        "description": "Will calculate the price of a product using sku and options",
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
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/getPrice"
              },
              "example": {
                "options": {
                  "printingmethod": "digital",
                  "copies": 500
                },
                "sku": "Flyers"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Retrieved a product",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/getPrice200"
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
      "getPrice": {
        "properties": {
          "deliveryPromise": {
            "enum": [
              0,
              1,
              2
            ],
            "title": "deliveryPromise",
            "type": "number",
            "description": "0 is standard\n1 is delivery insurance\n2 is delivery premium insurance"
          },
          "options": {
            "additionalProperties": true,
            "description": "Selected product properties and options",
            "title": "options",
            "type": "object"
          },
          "printCoupon": {
            "description": "Coupon code to be applied",
            "title": "printCoupon",
            "type": "string"
          },
          "sku": {
            "description": "Uniquely identifying sku",
            "title": "sku",
            "type": "string"
          },
          "variants": {
            "description": "Variants of the product in the same format",
            "items": {
              "additionalProperties": true,
              "type": "object"
            },
            "title": "variants",
            "type": "array"
          }
        },
        "required": [
          "deliveryPromise",
          "options",
          "sku"
        ],
        "type": "object"
      },
      "getPrice200": {
        "properties": {
          "includes": {
            "title": "includes",
            "type": "object"
          },
          "prices": {
            "properties": {
              "agreementPriceType": {
                "title": "agreementPriceType",
                "type": "string"
              },
              "deliveryPromisePremiumPrice": {
                "title": "deliveryPromisePremiumPrice",
                "type": "number"
              },
              "deliveryPromisePrice": {
                "title": "deliveryPromisePrice",
                "type": "number"
              },
              "discountPercentage": {
                "title": "discountPercentage",
                "type": "number"
              },
              "normalPrice": {
                "title": "normalPrice",
                "type": "number"
              },
              "productPrice": {
                "title": "productPrice",
                "type": "number"
              },
              "salesPrice": {
                "title": "salesPrice",
                "type": "number"
              },
              "urgencyPrice": {
                "title": "urgencyPrice",
                "type": "number"
              }
            },
            "required": [
              "agreementPriceType",
              "deliveryPromisePremiumPrice",
              "deliveryPromisePrice",
              "normalPrice",
              "productPrice",
              "salesPrice",
              "urgencyPrice"
            ],
            "title": "prices",
            "type": "object"
          }
        },
        "required": [
          "includes",
          "prices"
        ],
        "type": "object"
      }
    }
  }
}
```