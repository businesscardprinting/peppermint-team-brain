---
updatedAt: 2026-05-22T13:58:21.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Batch calculate prices

Calculate prices for multiple product configurations.

# OpenAPI definition

```json
{
  "openapi": "3.0.3",
  "info": {
    "version": "1.0.0",
    "title": "Product service",
    "description": "Provides product related functionality.",
    "termsOfService": "https://www.print.com/en/our-rules/",
    "contact": {
      "name": "print.com support",
      "email": "info@print.com",
      "url": "https://developer.print.com/"
    }
  },
  "servers": [
    {
      "url": "https://platform.print.com"
    }
  ],
  "security": [
    {
      "bearerAuth": []
    }
  ],
  "tags": [
    {
      "name": "product",
      "description": "Endpoints that handle product processing"
    }
  ],
  "paths": {
    "/products/batch/prices": {
      "post": {
        "summary": "Batch calculate prices",
        "description": "Calculate prices for multiple product configurations.",
        "operationId": "batch-calculate-prices",
        "tags": [
          "product"
        ],
        "requestBody": {
          "required": true,
          "description": "A list of pricing requests.",
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": [
                  "requests"
                ],
                "properties": {
                  "requests": {
                    "type": "array",
                    "minItems": 1,
                    "maxItems": 500,
                    "description": "List of configuration pricing requests",
                    "items": {
                      "type": "object",
                      "required": [
                        "sku",
                        "options",
                        "region",
                        "currency"
                      ],
                      "properties": {
                        "sku": {
                          "type": "string",
                          "description": "SKU of the product"
                        },
                        "options": {
                          "type": "object",
                          "description": "A generic, dynamic string‑to‑primitive map.\nKeys are strings; values may be string, number, or boolean.\n",
                          "x-oapi-codegen-extra-tags": {
                            "validate": "required,dive,keys,required,endkeys,required"
                          }
                        },
                        "region": {
                          "type": "string",
                          "description": "Customer region code (e.g. \"NL\")"
                        },
                        "currency": {
                          "type": "string",
                          "description": "Currency in which to calculate the price"
                        },
                        "delivery_promise": {
                          "type": "integer",
                          "format": "int32",
                          "description": "Enum for delivery promise type (0 = standard, 1 = insured, 2 = premium insured)"
                        }
                      }
                    }
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Batch price calculation successful",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "responses": {
                      "type": "array",
                      "description": "List of price calculation results",
                      "items": {
                        "type": "object",
                        "properties": {
                          "price": {
                            "type": "object",
                            "properties": {
                              "price": {
                                "type": "integer",
                                "format": "int64",
                                "description": "Final sales price including urgency price, delivery promise price and discount"
                              },
                              "delivery_promise_standard_price": {
                                "type": "integer",
                                "format": "int64",
                                "description": "Delivery promise price"
                              },
                              "delivery_promise_insured_price": {
                                "type": "integer",
                                "format": "int64",
                                "description": "Insured delivery promise price"
                              },
                              "delivery_promise_premium_price": {
                                "type": "integer",
                                "format": "int64",
                                "description": "Premium delivery promise price"
                              },
                              "urgency_price": {
                                "type": "integer",
                                "format": "int64",
                                "description": "Price of the urgency that was included in the price"
                              },
                              "discount": {
                                "type": "integer",
                                "format": "int64",
                                "description": "Discount applied to the price"
                              },
                              "supplier_id": {
                                "type": "string",
                                "description": "Identifier of the supplier where the product will be produced"
                              },
                              "supplier_country": {
                                "type": "string",
                                "description": "Country of the supplier where the product will be produced"
                              }
                            }
                          },
                          "error": {
                            "type": "string",
                            "description": "Error message, if any"
                          }
                        }
                      }
                    }
                  }
                }
              }
            }
          },
          "400": {
            "description": "Invalid request body"
          },
          "500": {
            "description": "Unexpected error, try again (later), and/or report to our development team if it persists.",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "required": [
                    "message"
                  ],
                  "properties": {
                    "message": {
                      "type": "string",
                      "description": "Human-readable error main message explaining what went wrong."
                    },
                    "details": {
                      "type": "array",
                      "description": "Optional list of additional error details.",
                      "items": {
                        "type": "object",
                        "required": [
                          "message"
                        ],
                        "properties": {
                          "message": {
                            "type": "string",
                            "description": "Human-readable error detailed message explaining what went wrong."
                          },
                          "target": {
                            "type": "string",
                            "description": "The target of the particular error (for example, the name of the property in error)."
                          }
                        }
                      }
                    }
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
        "description": "Authentication requires a valid JWT, which can be obtained as a result of calling the login endpoint.",
        "scheme": "bearer",
        "bearerFormat": "JWT"
      }
    }
  }
}
```