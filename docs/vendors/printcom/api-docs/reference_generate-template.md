---
updatedAt: 2026-07-30T14:17:23.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Generate a printjob template

Generates a production template from a product configuration.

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
      "name": "public-api",
      "description": "Public API"
    },
    {
      "name": "templates",
      "description": "Template generation"
    }
  ],
  "paths": {
    "/printjobs/templates": {
      "post": {
        "summary": "Generate a printjob template",
        "description": "Generates a production template from a product configuration.",
        "operationId": "generate-template",
        "tags": [
          "templates",
          "public-api"
        ],
        "security": [
          {
            "apiKey": []
          },
          {
            "bearerToken": []
          }
        ],
        "requestBody": {
          "required": true,
          "description": "Product configuration used to build the template.",
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "description": "Input used to generate a production template.",
                "required": [
                  "sku",
                  "options"
                ],
                "properties": {
                  "sku": {
                    "type": "string",
                    "minLength": 1,
                    "description": "Product SKU."
                  },
                  "options": {
                    "type": "object",
                    "description": "Product option values keyed by their product-property slug.",
                    "minProperties": 1,
                    "additionalProperties": {
                      "oneOf": [
                        {
                          "type": "string",
                          "minLength": 1
                        },
                        {
                          "type": "number"
                        },
                        {
                          "type": "boolean"
                        }
                      ]
                    }
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Generated printjob template",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "description": "The generated production template.",
                  "required": [
                    "template"
                  ],
                  "properties": {
                    "template": {
                      "type": "object",
                      "description": "A production-ready set of page dimensions, overlays, and safety settings.",
                      "required": [
                        "pages",
                        "bleed",
                        "safety",
                        "orientable"
                      ],
                      "properties": {
                        "pages": {
                          "type": "array",
                          "description": "Pages in production order.",
                          "items": {
                            "type": "object",
                            "description": "One production page in the generated template.",
                            "required": [
                              "number",
                              "plano_width",
                              "plano_height",
                              "elements",
                              "metadata"
                            ],
                            "properties": {
                              "number": {
                                "type": "integer",
                                "format": "int32",
                                "description": "One-based page number."
                              },
                              "plano_width": {
                                "type": "number",
                                "description": "Page plano width in millimetres."
                              },
                              "plano_height": {
                                "type": "number",
                                "description": "Page plano height in millimetres."
                              },
                              "elements": {
                                "type": "array",
                                "description": "Overlay elements to render on the page.",
                                "items": {
                                  "description": "A page element using the PDF create-API element types.",
                                  "oneOf": [
                                    {
                                      "allOf": [
                                        {
                                          "type": "object",
                                          "properties": {
                                            "type": {
                                              "type": "string",
                                              "example": "line"
                                            },
                                            "line-type": {
                                              "type": "string",
                                              "enum": [
                                                "dotted",
                                                "dashed"
                                              ],
                                              "description": "Type of line can be set to 'dotted' or 'dashed' (default is solid line)"
                                            }
                                          },
                                          "required": [
                                            "type"
                                          ]
                                        },
                                        {
                                          "type": "object",
                                          "required": [
                                            "color"
                                          ],
                                          "properties": {
                                            "color": {
                                              "type": "string",
                                              "pattern": "^(#[0-9a-f]{6})|(rgb\\([0-9]{1,3},[0-9]{1,3},[0-9]{1,3}\\))|(cmyk\\((100|[1-9]?[0-9])%,(100|[1-9]?[0-9])%,(100|[1-9]?[0-9])%,(100|[1-9]?[0-9])%\\))|(\\$[\\w \\-+_]+)$",
                                              "description": "Color of the element, will be used when element _color-name_ is not defined.\n\nCan be in the following formats:\n* #RRGGBB - RR, GG, BB are hexadecimal numbers (0-255). Results in a RGB color(space)\n* rgb(r,g,b) - r,g,b are integer numbers (0-255). Results in a RGB color(space)\n* cmyk(c%,m%,y%,k%) - c, m, y, k are integer numbers (0-100). Results in a CMYK color(space)\n"
                                            }
                                          }
                                        },
                                        {
                                          "type": "object",
                                          "properties": {
                                            "type": {
                                              "type": "string",
                                              "enum": [
                                                "line",
                                                "rectangle",
                                                "text",
                                                "image",
                                                "graphics",
                                                "pdf"
                                              ],
                                              "description": "Type of the element, the following types are available:\n\n* line - Straight line from left/bottom to right/top\n* rectangle - Rectangle sized with provided coords\n* text - Text limited by the provided coords\n* image - Bitmap image fit in the provided coords\n* graphics - Vector image fit in the provided coords\n* pdf - PDF image fit in the provided coords\n"
                                            },
                                            "coords": {
                                              "type": "object",
                                              "properties": {
                                                "x1": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "y1": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "x2": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "y2": {
                                                  "type": "number",
                                                  "format": "double"
                                                }
                                              },
                                              "description": "The location and size of the element.\n\nMight have slightly different meanings for different element types.\n",
                                              "required": [
                                                "x1",
                                                "y1",
                                                "x2",
                                                "y2"
                                              ]
                                            },
                                            "opacity": {
                                              "type": "number",
                                              "format": "double",
                                              "minimum": 0,
                                              "maximum": 1,
                                              "description": "Opacity (amount of transparency) of the element ranging from 0 (fully transparent) to 1 (fully opaque)."
                                            },
                                            "rotation": {
                                              "type": "number",
                                              "format": "double",
                                              "description": "Angle the element is placed at (degrees)"
                                            }
                                          },
                                          "required": [
                                            "type",
                                            "coords"
                                          ]
                                        }
                                      ]
                                    },
                                    {
                                      "allOf": [
                                        {
                                          "type": "object",
                                          "properties": {
                                            "type": {
                                              "type": "string",
                                              "example": "rectangle"
                                            }
                                          },
                                          "required": [
                                            "type"
                                          ]
                                        },
                                        {
                                          "type": "object",
                                          "required": [
                                            "color"
                                          ],
                                          "properties": {
                                            "color": {
                                              "type": "string",
                                              "pattern": "^(#[0-9a-f]{6})|(rgb\\([0-9]{1,3},[0-9]{1,3},[0-9]{1,3}\\))|(cmyk\\((100|[1-9]?[0-9])%,(100|[1-9]?[0-9])%,(100|[1-9]?[0-9])%,(100|[1-9]?[0-9])%\\))|(\\$[\\w \\-+_]+)$",
                                              "description": "Color of the element, will be used when element _color-name_ is not defined.\n\nCan be in the following formats:\n* #RRGGBB - RR, GG, BB are hexadecimal numbers (0-255). Results in a RGB color(space)\n* rgb(r,g,b) - r,g,b are integer numbers (0-255). Results in a RGB color(space)\n* cmyk(c%,m%,y%,k%) - c, m, y, k are integer numbers (0-100). Results in a CMYK color(space)\n"
                                            }
                                          }
                                        },
                                        {
                                          "type": "object",
                                          "properties": {
                                            "type": {
                                              "type": "string",
                                              "enum": [
                                                "line",
                                                "rectangle",
                                                "text",
                                                "image",
                                                "graphics",
                                                "pdf"
                                              ],
                                              "description": "Type of the element, the following types are available:\n\n* line - Straight line from left/bottom to right/top\n* rectangle - Rectangle sized with provided coords\n* text - Text limited by the provided coords\n* image - Bitmap image fit in the provided coords\n* graphics - Vector image fit in the provided coords\n* pdf - PDF image fit in the provided coords\n"
                                            },
                                            "coords": {
                                              "type": "object",
                                              "properties": {
                                                "x1": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "y1": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "x2": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "y2": {
                                                  "type": "number",
                                                  "format": "double"
                                                }
                                              },
                                              "description": "The location and size of the element.\n\nMight have slightly different meanings for different element types.\n",
                                              "required": [
                                                "x1",
                                                "y1",
                                                "x2",
                                                "y2"
                                              ]
                                            },
                                            "opacity": {
                                              "type": "number",
                                              "format": "double",
                                              "minimum": 0,
                                              "maximum": 1,
                                              "description": "Opacity (amount of transparency) of the element ranging from 0 (fully transparent) to 1 (fully opaque)."
                                            },
                                            "rotation": {
                                              "type": "number",
                                              "format": "double",
                                              "description": "Angle the element is placed at (degrees)"
                                            }
                                          },
                                          "required": [
                                            "type",
                                            "coords"
                                          ]
                                        }
                                      ]
                                    },
                                    {
                                      "allOf": [
                                        {
                                          "type": "object",
                                          "properties": {
                                            "type": {
                                              "type": "string",
                                              "example": "text"
                                            },
                                            "font-name": {
                                              "type": "string",
                                              "description": "Name of the font from the \"file\" property, used to draw the text.\n"
                                            },
                                            "font-size": {
                                              "type": "number",
                                              "format": "double",
                                              "description": "Size of the font to draw the text with (pt)",
                                              "minimum": 1
                                            },
                                            "text-align": {
                                              "type": "string",
                                              "enum": [
                                                "left",
                                                "center",
                                                "right"
                                              ],
                                              "description": "Alignment of the text in the provided coords.\n"
                                            },
                                            "text": {
                                              "type": "string",
                                              "minLength": 1
                                            }
                                          },
                                          "required": [
                                            "type",
                                            "font-name",
                                            "font-size",
                                            "text-align",
                                            "text"
                                          ]
                                        },
                                        {
                                          "type": "object",
                                          "required": [
                                            "color"
                                          ],
                                          "properties": {
                                            "color": {
                                              "type": "string",
                                              "pattern": "^(#[0-9a-f]{6})|(rgb\\([0-9]{1,3},[0-9]{1,3},[0-9]{1,3}\\))|(cmyk\\((100|[1-9]?[0-9])%,(100|[1-9]?[0-9])%,(100|[1-9]?[0-9])%,(100|[1-9]?[0-9])%\\))|(\\$[\\w \\-+_]+)$",
                                              "description": "Color of the element, will be used when element _color-name_ is not defined.\n\nCan be in the following formats:\n* #RRGGBB - RR, GG, BB are hexadecimal numbers (0-255). Results in a RGB color(space)\n* rgb(r,g,b) - r,g,b are integer numbers (0-255). Results in a RGB color(space)\n* cmyk(c%,m%,y%,k%) - c, m, y, k are integer numbers (0-100). Results in a CMYK color(space)\n"
                                            }
                                          }
                                        },
                                        {
                                          "type": "object",
                                          "properties": {
                                            "type": {
                                              "type": "string",
                                              "enum": [
                                                "line",
                                                "rectangle",
                                                "text",
                                                "image",
                                                "graphics",
                                                "pdf"
                                              ],
                                              "description": "Type of the element, the following types are available:\n\n* line - Straight line from left/bottom to right/top\n* rectangle - Rectangle sized with provided coords\n* text - Text limited by the provided coords\n* image - Bitmap image fit in the provided coords\n* graphics - Vector image fit in the provided coords\n* pdf - PDF image fit in the provided coords\n"
                                            },
                                            "coords": {
                                              "type": "object",
                                              "properties": {
                                                "x1": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "y1": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "x2": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "y2": {
                                                  "type": "number",
                                                  "format": "double"
                                                }
                                              },
                                              "description": "The location and size of the element.\n\nMight have slightly different meanings for different element types.\n",
                                              "required": [
                                                "x1",
                                                "y1",
                                                "x2",
                                                "y2"
                                              ]
                                            },
                                            "opacity": {
                                              "type": "number",
                                              "format": "double",
                                              "minimum": 0,
                                              "maximum": 1,
                                              "description": "Opacity (amount of transparency) of the element ranging from 0 (fully transparent) to 1 (fully opaque)."
                                            },
                                            "rotation": {
                                              "type": "number",
                                              "format": "double",
                                              "description": "Angle the element is placed at (degrees)"
                                            }
                                          },
                                          "required": [
                                            "type",
                                            "coords"
                                          ]
                                        },
                                        {
                                          "type": "object",
                                          "properties": {
                                            "file": {
                                              "type": "string",
                                              "description": "Either a location of the external file (HTTP, must be publicly accessible) or a reference to the uploaded file/part in the request body (multipart upload only)"
                                            }
                                          },
                                          "required": [
                                            "file"
                                          ]
                                        }
                                      ]
                                    },
                                    {
                                      "allOf": [
                                        {
                                          "type": "object",
                                          "properties": {
                                            "type": {
                                              "type": "string",
                                              "example": "image"
                                            }
                                          },
                                          "required": [
                                            "type"
                                          ]
                                        },
                                        {
                                          "type": "object",
                                          "properties": {
                                            "type": {
                                              "type": "string",
                                              "enum": [
                                                "line",
                                                "rectangle",
                                                "text",
                                                "image",
                                                "graphics",
                                                "pdf"
                                              ],
                                              "description": "Type of the element, the following types are available:\n\n* line - Straight line from left/bottom to right/top\n* rectangle - Rectangle sized with provided coords\n* text - Text limited by the provided coords\n* image - Bitmap image fit in the provided coords\n* graphics - Vector image fit in the provided coords\n* pdf - PDF image fit in the provided coords\n"
                                            },
                                            "coords": {
                                              "type": "object",
                                              "properties": {
                                                "x1": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "y1": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "x2": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "y2": {
                                                  "type": "number",
                                                  "format": "double"
                                                }
                                              },
                                              "description": "The location and size of the element.\n\nMight have slightly different meanings for different element types.\n",
                                              "required": [
                                                "x1",
                                                "y1",
                                                "x2",
                                                "y2"
                                              ]
                                            },
                                            "opacity": {
                                              "type": "number",
                                              "format": "double",
                                              "minimum": 0,
                                              "maximum": 1,
                                              "description": "Opacity (amount of transparency) of the element ranging from 0 (fully transparent) to 1 (fully opaque)."
                                            },
                                            "rotation": {
                                              "type": "number",
                                              "format": "double",
                                              "description": "Angle the element is placed at (degrees)"
                                            }
                                          },
                                          "required": [
                                            "type",
                                            "coords"
                                          ]
                                        },
                                        {
                                          "allOf": [
                                            {
                                              "type": "object",
                                              "properties": {
                                                "file": {
                                                  "type": "string",
                                                  "description": "Either a location of the external file (HTTP, must be publicly accessible) or a reference to the uploaded file/part in the request body (multipart upload only)"
                                                }
                                              },
                                              "required": [
                                                "file"
                                              ]
                                            },
                                            {
                                              "type": "object",
                                              "properties": {
                                                "fit-method": {
                                                  "type": "string",
                                                  "enum": [
                                                    "meet",
                                                    "entire"
                                                  ],
                                                  "description": "Method to fit the element within the provided coords\n\n* entire - Size to fit the coords (not keeping aspect ratio)\n* meet - Size to fit the coords (keeping aspect ratio)\n"
                                                }
                                              }
                                            }
                                          ]
                                        }
                                      ]
                                    },
                                    {
                                      "allOf": [
                                        {
                                          "type": "object",
                                          "required": [
                                            "type"
                                          ],
                                          "properties": {
                                            "type": {
                                              "type": "string",
                                              "example": "graphics"
                                            }
                                          }
                                        },
                                        {
                                          "type": "object",
                                          "properties": {
                                            "type": {
                                              "type": "string",
                                              "enum": [
                                                "line",
                                                "rectangle",
                                                "text",
                                                "image",
                                                "graphics",
                                                "pdf"
                                              ],
                                              "description": "Type of the element, the following types are available:\n\n* line - Straight line from left/bottom to right/top\n* rectangle - Rectangle sized with provided coords\n* text - Text limited by the provided coords\n* image - Bitmap image fit in the provided coords\n* graphics - Vector image fit in the provided coords\n* pdf - PDF image fit in the provided coords\n"
                                            },
                                            "coords": {
                                              "type": "object",
                                              "properties": {
                                                "x1": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "y1": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "x2": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "y2": {
                                                  "type": "number",
                                                  "format": "double"
                                                }
                                              },
                                              "description": "The location and size of the element.\n\nMight have slightly different meanings for different element types.\n",
                                              "required": [
                                                "x1",
                                                "y1",
                                                "x2",
                                                "y2"
                                              ]
                                            },
                                            "opacity": {
                                              "type": "number",
                                              "format": "double",
                                              "minimum": 0,
                                              "maximum": 1,
                                              "description": "Opacity (amount of transparency) of the element ranging from 0 (fully transparent) to 1 (fully opaque)."
                                            },
                                            "rotation": {
                                              "type": "number",
                                              "format": "double",
                                              "description": "Angle the element is placed at (degrees)"
                                            }
                                          },
                                          "required": [
                                            "type",
                                            "coords"
                                          ]
                                        },
                                        {
                                          "allOf": [
                                            {
                                              "type": "object",
                                              "properties": {
                                                "file": {
                                                  "type": "string",
                                                  "description": "Either a location of the external file (HTTP, must be publicly accessible) or a reference to the uploaded file/part in the request body (multipart upload only)"
                                                }
                                              },
                                              "required": [
                                                "file"
                                              ]
                                            },
                                            {
                                              "type": "object",
                                              "properties": {
                                                "fit-method": {
                                                  "type": "string",
                                                  "enum": [
                                                    "meet",
                                                    "entire"
                                                  ],
                                                  "description": "Method to fit the element within the provided coords\n\n* entire - Size to fit the coords (not keeping aspect ratio)\n* meet - Size to fit the coords (keeping aspect ratio)\n"
                                                }
                                              }
                                            }
                                          ]
                                        }
                                      ]
                                    },
                                    {
                                      "allOf": [
                                        {
                                          "type": "object",
                                          "properties": {
                                            "type": {
                                              "type": "string",
                                              "enum": [
                                                "line",
                                                "rectangle",
                                                "text",
                                                "image",
                                                "graphics",
                                                "pdf"
                                              ],
                                              "description": "Type of the element, the following types are available:\n\n* line - Straight line from left/bottom to right/top\n* rectangle - Rectangle sized with provided coords\n* text - Text limited by the provided coords\n* image - Bitmap image fit in the provided coords\n* graphics - Vector image fit in the provided coords\n* pdf - PDF image fit in the provided coords\n"
                                            },
                                            "coords": {
                                              "type": "object",
                                              "properties": {
                                                "x1": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "y1": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "x2": {
                                                  "type": "number",
                                                  "format": "double"
                                                },
                                                "y2": {
                                                  "type": "number",
                                                  "format": "double"
                                                }
                                              },
                                              "description": "The location and size of the element.\n\nMight have slightly different meanings for different element types.\n",
                                              "required": [
                                                "x1",
                                                "y1",
                                                "x2",
                                                "y2"
                                              ]
                                            },
                                            "opacity": {
                                              "type": "number",
                                              "format": "double",
                                              "minimum": 0,
                                              "maximum": 1,
                                              "description": "Opacity (amount of transparency) of the element ranging from 0 (fully transparent) to 1 (fully opaque)."
                                            },
                                            "rotation": {
                                              "type": "number",
                                              "format": "double",
                                              "description": "Angle the element is placed at (degrees)"
                                            }
                                          },
                                          "required": [
                                            "type",
                                            "coords"
                                          ]
                                        },
                                        {
                                          "type": "object",
                                          "properties": {
                                            "file": {
                                              "type": "string",
                                              "description": "Either a location of the external file (HTTP, must be publicly accessible) or a reference to the uploaded file/part in the request body (multipart upload only)"
                                            }
                                          },
                                          "required": [
                                            "file"
                                          ]
                                        },
                                        {
                                          "type": "object",
                                          "properties": {
                                            "type": {
                                              "type": "string",
                                              "example": "pdf"
                                            },
                                            "page-number": {
                                              "type": "integer",
                                              "default": 1,
                                              "description": "Page number to insert, starting from 1 (defaults to first page)"
                                            },
                                            "crop": {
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
                                          },
                                          "required": [
                                            "type"
                                          ]
                                        }
                                      ]
                                    }
                                  ],
                                  "discriminator": {
                                    "propertyName": "type",
                                    "mapping": {
                                      "line": "pdf.yaml#/components/schemas/page-element-line",
                                      "rectangle": "pdf.yaml#/components/schemas/page-element-rectangle",
                                      "text": "pdf.yaml#/components/schemas/page-element-text",
                                      "image": "pdf.yaml#/components/schemas/page-element-image",
                                      "graphics": "pdf.yaml#/components/schemas/page-element-graphics",
                                      "pdf": "pdf.yaml#/components/schemas/page-element-pdf"
                                    }
                                  }
                                }
                              },
                              "metadata": {
                                "type": "object",
                                "description": "Generator metadata, including the overlay type.",
                                "additionalProperties": {
                                  "type": "string"
                                }
                              }
                            }
                          }
                        },
                        "bleed": {
                          "type": "number",
                          "description": "Bleed allowance in millimetres."
                        },
                        "safety": {
                          "type": "number",
                          "description": "Safety margin in millimetres."
                        },
                        "orientable": {
                          "type": "boolean",
                          "description": "Whether the page layout can be rotated."
                        }
                      }
                    }
                  }
                }
              }
            }
          },
          "400": {
            "description": "Invalid request",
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
            "description": "Unauthorized",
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
          "500": {
            "description": "Unexpected error.",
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