---
updatedAt: 2026-07-16T15:02:25.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Batch calculate carbon emissions

Calculate CO2 emissions in grams for multiple product configurations.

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
    "/products/batch/carbon-emissions": {
      "post": {
        "summary": "Batch calculate carbon emissions",
        "description": "Calculate CO2 emissions in grams for multiple product configurations.",
        "operationId": "batch-calculate-carbon-emissions",
        "tags": [
          "product"
        ],
        "requestBody": {
          "required": true,
          "description": "A list of carbon emission calculation requests.",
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
                    "description": "List of carbon emission calculation requests",
                    "items": {
                      "type": "object",
                      "required": [
                        "sku",
                        "options"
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
            "description": "Batch carbon emission calculation successful",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "responses": {
                      "type": "array",
                      "description": "List of carbon emission calculation results",
                      "items": {
                        "type": "object",
                        "properties": {
                          "co2e": {
                            "type": "number",
                            "format": "double",
                            "description": "CO2 equivalent in grams"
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