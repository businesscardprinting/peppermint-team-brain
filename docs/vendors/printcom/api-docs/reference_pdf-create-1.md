---
updatedAt: 2026-07-16T14:57:50.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Create a PDF

This endpoint creates a PDF according to the provided instructions in the request body.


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
    "/pdf/create": {
      "post": {
        "summary": "Create a PDF",
        "operationId": "pdf-create",
        "description": "This endpoint creates a PDF according to the provided instructions in the request body.\n",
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
        "requestBody": {
          "description": "The request body contains a list of pages. Each page has some boxes/dimensions defined that are required for printing and its elements\n\nSome general remarks:\n* Each 'element type' takes different parameters, so it is best to checkout the _schema_ instead of the example values.\n* All dimensions, sizes, positions are in mm, unless noted otherwise.\n",
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": [
                  "pages"
                ],
                "properties": {
                  "base-pdf": {
                    "type": "string",
                    "description": "A base PDF document from which a new PDF document will be created.\nPlano size, bleed and safety boxes, and elements will be preserved in a new document\nfor each page that is present in the base PDF. \n\nEither a location of the external file (HTTP, must be publicly accessible) or a reference to the uploaded file/part in the request body (multipart upload only)\n"
                  },
                  "pages": {
                    "type": "array",
                    "minItems": 1,
                    "description": "Description of the pages of the new PDF document.",
                    "items": {
                      "type": "object",
                      "description": "Object describing the page and its elements.",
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
                          "description": "Bleed box of the page (margins related to plano, default: 0).\nMust be omitted for existing pages (pages from base PDF).\n"
                        },
                        "plano": {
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
                          "description": "Plano (content) size of the page.\nMust be provided for new pages.\nMust be omitted for existing pages (pages from base PDF).\n"
                        },
                        "safety": {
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
                          "description": "Safety zone of the page (margins related to plano, default: 0), used to calculate the art box in the PDF.\nMust be omitted for existing pages (pages from base PDF).\n"
                        },
                        "elements": {
                          "type": "array",
                          "description": "List of elements that should be added to the page (can be dropped or left empty for an empty page).\n\nDepending on the element 'type', its other/required properties will vary.\n",
                          "items": {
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
                                "line": "#/components/schemas/page-element-line",
                                "rectangle": "#/components/schemas/page-element-rectangle",
                                "text": "#/components/schemas/page-element-text",
                                "image": "#/components/schemas/page-element-image",
                                "graphics": "#/components/schemas/page-element-graphics",
                                "pdf": "#/components/schemas/page-element-pdf"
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
            "multipart/form-data": {
              "schema": {
                "type": "object",
                "properties": {
                  "document": {
                    "allOf": [
                      {
                        "type": "object",
                        "required": [
                          "pages"
                        ],
                        "properties": {
                          "base-pdf": {
                            "type": "string",
                            "description": "A base PDF document from which a new PDF document will be created.\nPlano size, bleed and safety boxes, and elements will be preserved in a new document\nfor each page that is present in the base PDF. \n\nEither a location of the external file (HTTP, must be publicly accessible) or a reference to the uploaded file/part in the request body (multipart upload only)\n"
                          },
                          "pages": {
                            "type": "array",
                            "minItems": 1,
                            "description": "Description of the pages of the new PDF document.",
                            "items": {
                              "type": "object",
                              "description": "Object describing the page and its elements.",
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
                                  "description": "Bleed box of the page (margins related to plano, default: 0).\nMust be omitted for existing pages (pages from base PDF).\n"
                                },
                                "plano": {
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
                                  "description": "Plano (content) size of the page.\nMust be provided for new pages.\nMust be omitted for existing pages (pages from base PDF).\n"
                                },
                                "safety": {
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
                                  "description": "Safety zone of the page (margins related to plano, default: 0), used to calculate the art box in the PDF.\nMust be omitted for existing pages (pages from base PDF).\n"
                                },
                                "elements": {
                                  "type": "array",
                                  "description": "List of elements that should be added to the page (can be dropped or left empty for an empty page).\n\nDepending on the element 'type', its other/required properties will vary.\n",
                                  "items": {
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
                                        "line": "#/components/schemas/page-element-line",
                                        "rectangle": "#/components/schemas/page-element-rectangle",
                                        "text": "#/components/schemas/page-element-text",
                                        "image": "#/components/schemas/page-element-image",
                                        "graphics": "#/components/schemas/page-element-graphics",
                                        "pdf": "#/components/schemas/page-element-pdf"
                                      }
                                    }
                                  }
                                }
                              }
                            }
                          }
                        }
                      }
                    ],
                    "description": "Additional information to create the PDF."
                  },
                  "file": {
                    "type": "array",
                    "description": "List of files to be used in the generated PDF, can be images (PNG and JPEG), graphics (SVG), fonts (TTF, OTF, WOFF) and other PDFs.",
                    "items": {
                      "type": "string",
                      "format": "binary"
                    }
                  }
                },
                "required": [
                  "document"
                ]
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "PDF got created successfully.",
            "content": {
              "application/json": {
                "schema": {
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
                }
              }
            }
          },
          "400": {
            "description": "Bad request, the request body contained illegal content. Check the returned message for more information.",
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
                  "message": "Unknown element type (circle) provided"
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