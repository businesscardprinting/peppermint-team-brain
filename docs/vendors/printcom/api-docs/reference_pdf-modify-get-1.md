---
updatedAt: 2026-07-16T14:57:50.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Get Modify PDF request result

Returns the result of the modify request processing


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
      "name": "pdf",
      "description": "PDF endpoints"
    }
  ],
  "paths": {
    "/pdf/modify/{id}": {
      "parameters": [
        {
          "name": "id",
          "in": "path",
          "schema": {
            "type": "string"
          },
          "required": true,
          "description": "The ID of the modify request"
        }
      ],
      "get": {
        "summary": "Get Modify PDF request result",
        "operationId": "pdf-modify-get",
        "description": "Returns the result of the modify request processing\n",
        "tags": [
          "pdf"
        ],
        "parameters": [
          {
            "name": "disable-download-url",
            "in": "query",
            "required": false,
            "description": "Optional flag, allows to disable creating download PDF url.",
            "schema": {
              "type": "boolean"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Modify request results",
            "content": {
              "application/json": {
                "schema": {
                  "allOf": [
                    {
                      "type": "object",
                      "required": [
                        "url"
                      ],
                      "properties": {
                        "url": {
                          "type": "string",
                          "format": "uri",
                          "description": "Platform URL of the resulting PDF, to be used in successive calls."
                        },
                        "original-url": {
                          "type": "string",
                          "format": "uri",
                          "description": "Platform URL of the original/uploaded PDF, to be used in successive calls."
                        },
                        "download-url": {
                          "type": "string",
                          "format": "uri",
                          "description": "Download URL allows to download resulting PDF, valid for a short period of time."
                        }
                      }
                    },
                    {
                      "type": "object",
                      "properties": {
                        "status": {
                          "type": "string",
                          "enum": [
                            "PROCESSING",
                            "PROCESSED",
                            "FAILED"
                          ]
                        },
                        "id": {
                          "type": "string"
                        },
                        "failure_reason": {
                          "type": "string"
                        }
                      },
                      "required": [
                        "id",
                        "status"
                      ]
                    }
                  ]
                }
              }
            }
          },
          "401": {
            "description": "Bearer token was not provided or not valid.",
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
                },
                "example": {
                  "message": "Authorization missing"
                }
              }
            }
          },
          "404": {
            "description": "PDF/file not found.",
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
                },
                "example": {
                  "message": "File unknown.pdf not found"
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