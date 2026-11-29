---
updatedAt: 2026-07-16T14:57:50.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Modify PDF

Modify the PDF using action processors (currently PitStop only).

The request should contain either JSON with a location to find the PDF document and action file, or a multipart upload containing them both.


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
    "/pdf/modify": {
      "post": {
        "summary": "Modify PDF",
        "operationId": "pdf-modify",
        "description": "Modify the PDF using action processors (currently PitStop only).\n\nThe request should contain either JSON with a location to find the PDF document and action file, or a multipart upload containing them both.\n",
        "tags": [
          "pdf"
        ],
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "allOf": [
                  {
                    "type": "object",
                    "properties": {
                      "processor": {
                        "type": "string",
                        "default": "pitstop",
                        "description": "Processor that performs the action(s). Each processor will be able to handle its own (type of) action(s).\n\nAvailable processors:\n* pitstop (default) - Runs PitStop actions defined by an Enfocus Action List (EAL) file.\n",
                        "enum": [
                          "pitstop"
                        ]
                      },
                      "variables": {
                        "type": "object",
                        "description": "Map/dictionary containing variable name/value pairs that are required by the action.\n\nValues must have one of the following types: boolean, number or string.\n",
                        "example": {
                          "width": 200,
                          "height": 100
                        },
                        "additionalProperties": {
                          "oneOf": [
                            {
                              "type": "boolean"
                            },
                            {
                              "type": "number"
                            },
                            {
                              "type": "string"
                            }
                          ]
                        }
                      }
                    }
                  },
                  {
                    "type": "object",
                    "properties": {
                      "pdf-url": {
                        "type": "string",
                        "format": "uri",
                        "pattern": "^(https?|print):\\/\\/",
                        "description": "Location of the PDF to modify, either on the platform ('print' URI scheme) or a public HTTP accessible location."
                      },
                      "action-url": {
                        "type": "string",
                        "format": "uri",
                        "pattern": "^(https?|print):\\/\\/",
                        "description": "Location of the file containing the action descriptions for the processor, either on the platform ('print' URI scheme) or a public HTTP accessible location."
                      }
                    },
                    "required": [
                      "pdf-url",
                      "action-url"
                    ]
                  }
                ]
              }
            },
            "multipart/form-data": {
              "schema": {
                "type": "object",
                "properties": {
                  "document": {
                    "allOf": [
                      {
                        "type": "object",
                        "properties": {
                          "processor": {
                            "type": "string",
                            "default": "pitstop",
                            "description": "Processor that performs the action(s). Each processor will be able to handle its own (type of) action(s).\n\nAvailable processors:\n* pitstop (default) - Runs PitStop actions defined by an Enfocus Action List (EAL) file.\n",
                            "enum": [
                              "pitstop"
                            ]
                          },
                          "variables": {
                            "type": "object",
                            "description": "Map/dictionary containing variable name/value pairs that are required by the action.\n\nValues must have one of the following types: boolean, number or string.\n",
                            "example": {
                              "width": 200,
                              "height": 100
                            },
                            "additionalProperties": {
                              "oneOf": [
                                {
                                  "type": "boolean"
                                },
                                {
                                  "type": "number"
                                },
                                {
                                  "type": "string"
                                }
                              ]
                            }
                          }
                        }
                      }
                    ],
                    "description": "Additional information about the action(s) to perform."
                  },
                  "file-pdf": {
                    "type": "string",
                    "format": "binary",
                    "description": "PDF file to modify."
                  },
                  "file-action": {
                    "type": "string",
                    "format": "binary",
                    "description": "File containing the action descriptions for the processor."
                  }
                },
                "required": [
                  "document",
                  "file-pdf",
                  "file-action"
                ]
              },
              "encoding": {
                "file": {
                  "contentType": "application/pdf"
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Modifications were applied successful.",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "The id of the started modify job. Used to later retrieve the result URLs.\n"
                    }
                  }
                }
              }
            }
          },
          "400": {
            "description": "Something is missing or wrong in the request. Check the returned message for more information.",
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
                  "message": "Unknown action 'my-action' provided."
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