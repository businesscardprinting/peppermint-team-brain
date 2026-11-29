---
updatedAt: 2026-10-01T09:25:42.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Batch calculate prices per country

Calculate prices for multiple product configurations, returning one calculated
price for each available supplier production country.

Unlike `/products/batch/prices`, which returns a single selected price per
request, this endpoint returns every viable country price for each request.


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
    "/products/batch/prices-per-country": {
      "post": {
        "summary": "Batch calculate prices per country",
        "description": "Calculate prices for multiple product configurations, returning one calculated\nprice for each available supplier production country.\n\nUnlike `/products/batch/prices`, which returns a single selected price per\nrequest, this endpoint returns every viable country price for each request.\n",
        "operationId": "batch-calculate-prices-per-country",
        "tags": [
          "product"
        ],
        "requestBody": {
          "required": true,
          "description": "A list of pricing requests. Each item accepts the same customer-facing fields\nas `/products/batch/prices`, except `region` which is derived from authentication.\n",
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
                      "additionalProperties": false,
                      "required": [
                        "sku",
                        "options",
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
                        "currency": {
                          "type": "string",
                          "description": "Currency in which to calculate the price"
                        },
                        "delivery_promise": {
                          "type": "integer",
                          "format": "int32",
                          "description": "Enum for delivery promise type (0 = standard, 1 = insured, 2 = premium insured)"
                        }
                      },
                      "description": "Price calculation input for one product configuration.\n"
                    }
                  }
                }
              },
              "examples": {
                "validRequest": {
                  "summary": "Single product configuration",
                  "value": {
                    "requests": [
                      {
                        "sku": "flyers",
                        "options": {
                          "copies": 10,
                          "size": "a4",
                          "material": "paper",
                          "printingmethod": "digital",
                          "printtype": "44",
                          "urgency": "standard"
                        },
                        "currency": "EUR",
                        "delivery_promise": 0
                      }
                    ]
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Batch price calculation successful. Each response item contains a `prices`\narray with one calculated price per available supplier country, or an\n`error` when that item could not be priced.\n",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "responses": {
                      "type": "array",
                      "description": "List of per-country price calculation results",
                      "items": {
                        "type": "object",
                        "properties": {
                          "prices": {
                            "type": "array",
                            "description": "Calculated prices for each available supplier production country.\nEmpty when `error` is set.\n",
                            "items": {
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
                },
                "examples": {
                  "successfulResponse": {
                    "summary": "Prices for two supplier countries",
                    "value": {
                      "responses": [
                        {
                          "prices": [
                            {
                              "price": 16005,
                              "delivery_promise_standard_price": 0,
                              "delivery_promise_insured_price": 1295,
                              "delivery_promise_premium_price": 2295,
                              "urgency_price": 1455,
                              "discount": 0,
                              "supplier_id": "11111111-1111-1111-1111-111111111111",
                              "supplier_country": "NL"
                            },
                            {
                              "price": 17270,
                              "delivery_promise_standard_price": 0,
                              "delivery_promise_insured_price": 1295,
                              "delivery_promise_premium_price": 2475,
                              "urgency_price": 1570,
                              "discount": 0,
                              "supplier_id": "22222222-2222-2222-2222-222222222222",
                              "supplier_country": "EN"
                            }
                          ]
                        }
                      ]
                    }
                  }
                }
              }
            }
          },
          "400": {
            "description": "Invalid request body",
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
          },
          "401": {
            "description": "API key was not provided or not valid.",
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
          },
          "default": {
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