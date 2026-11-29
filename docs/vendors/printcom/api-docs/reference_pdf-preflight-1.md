---
updatedAt: 2026-07-16T14:57:50.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Preflight PDF and apply fixes

The preflight endpoint checks the PDF for printing issues using the provided information/template.
Solutions for found issues are applied when possible.
The (modified) PDF is made available to check the results (especially recommended when fixes have the need-check flags set), note that the 'modified PDF' is overwritten for consecutive calls to this endpoint with either the original or modified PDF.

List of available template names/identifiers
* "abc" - ABC checking
* "def" - DEF checking

The request should contain either JSON with a location to find the PDF document to preflight, or a direct (multipart) upload of the document.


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
    "/pdf/preflight": {
      "post": {
        "summary": "Preflight PDF and apply fixes",
        "operationId": "pdf-preflight",
        "description": "The preflight endpoint checks the PDF for printing issues using the provided information/template.\nSolutions for found issues are applied when possible.\nThe (modified) PDF is made available to check the results (especially recommended when fixes have the need-check flags set), note that the 'modified PDF' is overwritten for consecutive calls to this endpoint with either the original or modified PDF.\n\nList of available template names/identifiers\n* \"abc\" - ABC checking\n* \"def\" - DEF checking\n\nThe request should contain either JSON with a location to find the PDF document to preflight, or a direct (multipart) upload of the document.\n",
        "tags": [
          "pdf"
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "allOf": [
                  {
                    "type": "object"
                  },
                  {
                    "type": "object",
                    "required": [
                      "profile",
                      "template",
                      "bleed"
                    ],
                    "properties": {
                      "bleed": {
                        "allOf": [
                          {
                            "type": "object",
                            "properties": {
                              "left": {
                                "type": "number",
                                "format": "double",
                                "minimum": 0
                              },
                              "right": {
                                "type": "number",
                                "format": "double",
                                "minimum": 0
                              },
                              "top": {
                                "type": "number",
                                "format": "double",
                                "minimum": 0
                              },
                              "bottom": {
                                "type": "number",
                                "format": "double",
                                "minimum": 0
                              }
                            },
                            "required": [
                              "left",
                              "right",
                              "top",
                              "bottom"
                            ],
                            "description": "Box in mm per side"
                          }
                        ],
                        "description": "Margins between the bleedbox and trimbox."
                      },
                      "profile": {
                        "type": "string",
                        "enum": [
                          "GWG_SheetCmyk_2015 CMYK",
                          "GWG_SheetCmyk_2015 CMYK + RGB"
                        ],
                        "description": "Selects a PitStop Preflight profile. GWG-prefixed profiles are the industry standard profiles by the Ghent Workgroup.\nMore information can be found at https://gwg.org/technical-specifications/gwg-2015-specifications/.\n"
                      },
                      "template": {
                        "type": "array",
                        "items": {
                          "allOf": [
                            {
                              "type": "object",
                              "properties": {
                                "width": {
                                  "type": "number",
                                  "format": "double",
                                  "minimum": 0,
                                  "exclusiveMinimum": true
                                },
                                "height": {
                                  "type": "number",
                                  "format": "double",
                                  "minimum": 0,
                                  "exclusiveMinimum": true
                                }
                              },
                              "required": [
                                "width",
                                "height"
                              ]
                            }
                          ],
                          "required": [
                            "height",
                            "width"
                          ]
                        },
                        "description": "Template describes the requirements of the PDF file per page.\nThe items should  match all the PDF page(s) in the same order.\n\nNote: Sizes are in mm and checked with a margin of 0.1mm.\n"
                      }
                    }
                  },
                  {
                    "properties": {
                      "url": {
                        "type": "string",
                        "format": "uri",
                        "pattern": "^(https?|print):\\/\\/",
                        "description": "Location of the PDF to check, either on the platform ('print' URI scheme) or a public HTTP accessible location."
                      }
                    }
                  }
                ],
                "required": [
                  "url",
                  "profile",
                  "template"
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
                        "required": [
                          "profile",
                          "template",
                          "bleed"
                        ],
                        "properties": {
                          "bleed": {
                            "allOf": [
                              {
                                "type": "object",
                                "properties": {
                                  "left": {
                                    "type": "number",
                                    "format": "double",
                                    "minimum": 0
                                  },
                                  "right": {
                                    "type": "number",
                                    "format": "double",
                                    "minimum": 0
                                  },
                                  "top": {
                                    "type": "number",
                                    "format": "double",
                                    "minimum": 0
                                  },
                                  "bottom": {
                                    "type": "number",
                                    "format": "double",
                                    "minimum": 0
                                  }
                                },
                                "required": [
                                  "left",
                                  "right",
                                  "top",
                                  "bottom"
                                ],
                                "description": "Box in mm per side"
                              }
                            ],
                            "description": "Margins between the bleedbox and trimbox."
                          },
                          "profile": {
                            "type": "string",
                            "enum": [
                              "GWG_SheetCmyk_2015 CMYK",
                              "GWG_SheetCmyk_2015 CMYK + RGB"
                            ],
                            "description": "Selects a PitStop Preflight profile. GWG-prefixed profiles are the industry standard profiles by the Ghent Workgroup.\nMore information can be found at https://gwg.org/technical-specifications/gwg-2015-specifications/.\n"
                          },
                          "template": {
                            "type": "array",
                            "items": {
                              "allOf": [
                                {
                                  "type": "object",
                                  "properties": {
                                    "width": {
                                      "type": "number",
                                      "format": "double",
                                      "minimum": 0,
                                      "exclusiveMinimum": true
                                    },
                                    "height": {
                                      "type": "number",
                                      "format": "double",
                                      "minimum": 0,
                                      "exclusiveMinimum": true
                                    }
                                  },
                                  "required": [
                                    "width",
                                    "height"
                                  ]
                                }
                              ],
                              "required": [
                                "height",
                                "width"
                              ]
                            },
                            "description": "Template describes the requirements of the PDF file per page.\nThe items should  match all the PDF page(s) in the same order.\n\nNote: Sizes are in mm and checked with a margin of 0.1mm.\n"
                          }
                        }
                      }
                    ],
                    "description": "Additional information to perform the check."
                  },
                  "file": {
                    "type": "string",
                    "format": "binary",
                    "description": "PDF file to check."
                  }
                },
                "required": [
                  "document",
                  "file"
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
          "201": {
            "description": "Preflight job was accepted; poll GET /pdf/preflight/{id} for results.",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "id": {
                      "type": "string",
                      "description": "The id of the started preflight job. Used to later retrieve the report.\n"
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
                  "message": "Unknown template 'my-template' provided."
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