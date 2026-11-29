---
updatedAt: 2026-07-16T14:57:50.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Batch get product specifications

Send an array of product specification queries.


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
    "/products/batch/specs": {
      "post": {
        "summary": "Batch get product specifications",
        "description": "Send an array of product specification queries.\n",
        "operationId": "batch-get-product-specifications",
        "tags": [
          "product"
        ],
        "requestBody": {
          "description": "An object with `products` key containing an array of product queries. Each object must include a `sku` and at least one `options` entry.\n",
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": [
                  "products"
                ],
                "properties": {
                  "products": {
                    "type": "array",
                    "minItems": 1,
                    "maxItems": 500,
                    "description": "You must provide at least one product query object in the products array",
                    "x-oapi-codegen-extra-tags": {
                      "validate": "required,min=1,dive"
                    },
                    "items": {
                      "type": "object",
                      "required": [
                        "sku",
                        "options"
                      ],
                      "properties": {
                        "sku": {
                          "type": "string",
                          "x-oapi-codegen-extra-tags": {
                            "validate": "required,min=1",
                            "name": "sku"
                          }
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
              },
              "examples": {
                "validRequest": {
                  "summary": "Single valid item",
                  "value": {
                    "products": [
                      {
                        "sku": "pavement-sign-posters",
                        "options": {
                          "copies": 1,
                          "size": "a2",
                          "clean_cut": "yes",
                          "customer_packing_option": "rolled_up_in_box",
                          "printingmethod": "digital",
                          "material": "115gr_blueback",
                          "packaging_extras": "packaging_handling",
                          "printtype": "40",
                          "urgency": "standard"
                        }
                      }
                    ]
                  }
                },
                "badRequest": {
                  "summary": "Missing options",
                  "value": {
                    "products": [
                      {
                        "sku": "pavement-sign-posters",
                        "options": {}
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
            "description": "Product specifications details retrieved successfully",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "required": [
                    "specs"
                  ],
                  "properties": {
                    "specs": {
                      "type": "array",
                      "items": {
                        "oneOf": [
                          {
                            "type": "object",
                            "required": [
                              "error"
                            ],
                            "properties": {
                              "error": {
                                "type": "string",
                                "description": "Error message, if any."
                              }
                            }
                          },
                          {
                            "type": "object",
                            "required": [
                              "sku",
                              "grammage",
                              "width",
                              "height",
                              "planoWidth",
                              "planoHeight",
                              "squareMm",
                              "squareMmTotal",
                              "planoSquareMm",
                              "planoSquareMmTotal",
                              "longestDimension",
                              "shortestDimension",
                              "options",
                              "enrichments",
                              "includes"
                            ],
                            "properties": {
                              "sku": {
                                "type": "string",
                                "description": "The SKU of the product",
                                "nullable": false
                              },
                              "coverMaterial": {
                                "type": "string",
                                "nullable": true,
                                "description": "In case of cover‐material self‐cover, this is the material value",
                                "x-go-name": "CoverMaterial",
                                "x-oapi-codegen-extra-tags": {
                                  "json": "coverMaterial"
                                }
                              },
                              "coverMaterialSelfCover": {
                                "type": "boolean",
                                "nullable": true,
                                "description": "Whether the cover material is self‐cover"
                              },
                              "grammage": {
                                "type": "number",
                                "format": "double",
                                "description": "Weight of the material"
                              },
                              "folds": {
                                "type": "integer",
                                "format": "int64",
                                "nullable": true,
                                "description": "In case of a folded product, the amount of folds"
                              },
                              "width": {
                                "type": "number",
                                "format": "double",
                                "description": "Width of the product in mm"
                              },
                              "height": {
                                "type": "number",
                                "format": "double",
                                "description": "Height of the product in mm"
                              },
                              "planoWidth": {
                                "type": "number",
                                "format": "double",
                                "description": "Plano width of the product in mm"
                              },
                              "planoHeight": {
                                "type": "number",
                                "format": "double",
                                "description": "Plano height of the product in mm"
                              },
                              "squareMm": {
                                "type": "number",
                                "format": "double",
                                "description": "The square‐mm of the product"
                              },
                              "squareMmTotal": {
                                "type": "number",
                                "format": "double",
                                "description": "The square‐mm multiplied by copies/pages"
                              },
                              "planoSquareMm": {
                                "type": "number",
                                "format": "double",
                                "description": "The square‐mm of the plano product"
                              },
                              "planoSquareMmTotal": {
                                "type": "number",
                                "format": "double",
                                "description": "The square‐mm total for the plano product"
                              },
                              "longestDimension": {
                                "type": "number",
                                "format": "double",
                                "description": "The longest plano dimension in mm"
                              },
                              "shortestDimension": {
                                "type": "number",
                                "format": "double",
                                "description": "The shortest plano dimension in mm"
                              },
                              "spineWidth": {
                                "type": "number",
                                "format": "double",
                                "description": "Thickness of the spine in mm",
                                "x-go-name": "SpineWidth",
                                "x-oapi-codegen-extra-tags": {
                                  "json": "spineWidth,omitempty"
                                }
                              },
                              "options": {
                                "type": "object",
                                "description": "A generic, dynamic string‑to‑primitive map.\nKeys are strings; values may be string, number, or boolean.\n",
                                "x-oapi-codegen-extra-tags": {
                                  "validate": "required,dive,keys,required,endkeys,required"
                                }
                              },
                              "includes": {
                                "type": "object",
                                "description": "A generic, dynamic string‑to‑primitive map.\nKeys are strings; values may be string, number, or boolean.\n",
                                "x-oapi-codegen-extra-tags": {
                                  "validate": "required,dive,keys,required,endkeys,required"
                                }
                              },
                              "enrichments": {
                                "type": "object",
                                "description": "Property‐option enrichments for this configuration",
                                "additionalProperties": {
                                  "type": "object",
                                  "description": "A generic, dynamic string‑to‑primitive map.\nKeys are strings; values may be string, number, or boolean.\n",
                                  "x-oapi-codegen-extra-tags": {
                                    "validate": "required,dive,keys,required,endkeys,required"
                                  }
                                }
                              }
                            }
                          }
                        ]
                      }
                    }
                  }
                }
              }
            }
          },
          "400": {
            "description": "Invalid request body, ensure it matches the list of product spec query object.",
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