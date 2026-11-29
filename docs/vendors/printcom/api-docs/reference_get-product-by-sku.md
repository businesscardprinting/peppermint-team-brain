---
updatedAt: 2026-07-16T15:02:32.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Get product by SKU

Retrieves a single product by its SKU.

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
    "/products/{sku}": {
      "parameters": [
        {
          "name": "sku",
          "in": "path",
          "required": true,
          "schema": {
            "type": "string",
            "minLength": 1
          },
          "description": "SKU of the product to retrieve"
        }
      ],
      "get": {
        "summary": "Get product by SKU",
        "description": "Retrieves a single product by its SKU.",
        "operationId": "get-product-by-sku",
        "tags": [
          "product"
        ],
        "responses": {
          "200": {
            "description": "Product retrieved successfully",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "required": [
                    "sku",
                    "bleed",
                    "exclude_groups",
                    "max_designs",
                    "properties"
                  ],
                  "properties": {
                    "sku": {
                      "type": "string",
                      "description": "Unique identifier of the product"
                    },
                    "bleed": {
                      "type": "object",
                      "required": [
                        "internal",
                        "external"
                      ],
                      "properties": {
                        "internal": {
                          "type": "number",
                          "format": "float",
                          "description": "Bleed used for internal processing"
                        },
                        "external": {
                          "type": "number",
                          "format": "float",
                          "description": "Bleed communicated to external users"
                        }
                      }
                    },
                    "dpi": {
                      "type": "object",
                      "required": [
                        "advised",
                        "minimum"
                      ],
                      "properties": {
                        "advised": {
                          "type": "integer",
                          "format": "uint32",
                          "description": "Advised DPI for the product"
                        },
                        "minimum": {
                          "type": "integer",
                          "format": "uint32",
                          "description": "Minimum DPI for the product"
                        }
                      }
                    },
                    "exclude_groups": {
                      "type": "array",
                      "description": "List of exclude groups",
                      "items": {
                        "type": "object",
                        "required": [
                          "excludes"
                        ],
                        "properties": {
                          "excludes": {
                            "type": "array",
                            "items": {
                              "type": "object",
                              "required": [
                                "property_slug",
                                "options"
                              ],
                              "properties": {
                                "property_slug": {
                                  "type": "string",
                                  "description": "Slug of the excluded property"
                                },
                                "options": {
                                  "type": "array",
                                  "description": "The property options to exclude",
                                  "items": {
                                    "type": "string"
                                  }
                                }
                              }
                            }
                          }
                        }
                      }
                    },
                    "max_designs": {
                      "type": "integer",
                      "format": "uint32",
                      "description": "Maximum amount of designs allowed per order item"
                    },
                    "properties": {
                      "type": "array",
                      "description": "List of properties assigned to the product",
                      "items": {
                        "type": "object",
                        "required": [
                          "slug",
                          "options",
                          "range_sets"
                        ],
                        "properties": {
                          "slug": {
                            "type": "string",
                            "description": "Human readable unique identifier"
                          },
                          "options": {
                            "type": "array",
                            "items": {
                              "type": "object",
                              "required": [
                                "slug",
                                "nullable",
                                "supplier_check"
                              ],
                              "properties": {
                                "slug": {
                                  "type": "string",
                                  "description": "Human readable unique identifier"
                                },
                                "nullable": {
                                  "type": "boolean",
                                  "description": "Whether the option is nullable"
                                },
                                "supplier_check": {
                                  "type": "boolean",
                                  "description": "Whether this option needs to be checked by the supplier"
                                },
                                "min_width": {
                                  "type": "integer",
                                  "format": "uint32",
                                  "nullable": true,
                                  "description": "Custom width minimum in millimeters"
                                },
                                "max_width": {
                                  "type": "integer",
                                  "format": "uint32",
                                  "nullable": true,
                                  "description": "Custom width maximum in millimeters"
                                },
                                "min_height": {
                                  "type": "integer",
                                  "format": "uint32",
                                  "nullable": true,
                                  "description": "Custom height minimum in millimeters"
                                },
                                "max_height": {
                                  "type": "integer",
                                  "format": "uint32",
                                  "nullable": true,
                                  "description": "Custom height maximum in millimeters"
                                }
                              }
                            }
                          },
                          "range_sets": {
                            "type": "array",
                            "items": {
                              "type": "object",
                              "required": [
                                "printing_method",
                                "steps"
                              ],
                              "properties": {
                                "printing_method": {
                                  "type": "string",
                                  "description": "Printing method for which this range set is valid"
                                },
                                "steps": {
                                  "type": "array",
                                  "items": {
                                    "type": "object",
                                    "required": [
                                      "min",
                                      "max",
                                      "steps"
                                    ],
                                    "properties": {
                                      "min": {
                                        "type": "integer",
                                        "format": "uint32",
                                        "description": "Minimal value of this step"
                                      },
                                      "max": {
                                        "type": "integer",
                                        "format": "uint32",
                                        "description": "Maximal value of this step"
                                      },
                                      "steps": {
                                        "type": "integer",
                                        "format": "uint32",
                                        "description": "Step size"
                                      }
                                    }
                                  }
                                }
                              }
                            }
                          },
                          "area_width": {
                            "type": "number",
                            "format": "double",
                            "nullable": true,
                            "description": "Printing area width of textile product in mm"
                          },
                          "area_height": {
                            "type": "number",
                            "format": "double",
                            "nullable": true,
                            "description": "Printing area height of textile product in mm"
                          },
                          "required": {
                            "type": "boolean",
                            "nullable": true,
                            "description": "Whether the property is required"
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
          "404": {
            "description": "Product not found.",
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