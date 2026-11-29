---
updatedAt: 2026-05-27T08:39:32.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# /shipping/shipping-possibilities

Returns shipping possibilities grouped by delivery date for specified product and delivery address.

# OpenAPI definition

```json
{
  "openapi": "3.0.3",
  "info": {
    "version": "1.0.0",
    "title": "Print.com API",
    "description": "API for working with Print.com",
    "license": {
      "name": "MIT"
    },
    "contact": {
      "name": "API Support",
      "url": "https://developer.print.com/support",
      "email": "support@example.com"
    }
  },
  "servers": [
    {
      "url": "https://api.print.com",
      "description": "Production"
    },
    {
      "url": "https://api.stg.print.com",
      "description": "Staging"
    }
  ],
  "security": [
    {
      "bearerAuth": []
    }
  ],
  "paths": {
    "/shipping/shipping-possibilities": {
      "post": {
        "tags": [
          "ShippingPossibilities"
        ],
        "operationId": "RetrieveShippingPossibilities",
        "description": "Returns shipping possibilities grouped by delivery date for specified product and delivery address.",
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/ShippingPossibilitiesRequest"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Shipping possibilities grouped by delivery date.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ShippingPossibilitiesResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "default": {
            "$ref": "#/components/responses/InternalError"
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
    },
    "schemas": {
      "ItemOptions": {
        "type": "object",
        "description": "Order item options.",
        "required": [
          "copies",
          "urgency"
        ],
        "additionalProperties": {
          "anyOf": [
            {
              "additionalProperties": true,
              "properties": {},
              "type": "object"
            },
            {
              "type": "string"
            },
            {
              "type": "integer"
            }
          ]
        },
        "properties": {
          "copies": {
            "description": "Number of copies for this order item.",
            "anyOf": [
              {
                "type": "string"
              },
              {
                "type": "integer"
              }
            ]
          },
          "urgency": {
            "type": "string",
            "description": "Urgency for how fast the order item needs to be produced.\nPossible values: 'urgent', 'quick' or 'standard'.\n"
          }
        }
      },
      "ItemShipment": {
        "type": "object",
        "description": "Where the order item needs to be shipped.",
        "required": [
          "address",
          "copies",
          "price"
        ],
        "properties": {
          "address": {
            "description": "Shipping address",
            "properties": {
              "city": {
                "type": "string"
              },
              "cocNr": {
                "type": "string"
              },
              "companyName": {
                "type": "string"
              },
              "country": {
                "type": "string"
              },
              "email": {
                "type": "string"
              },
              "extraAddressLine": {
                "description": "Extra address line e.g. bilding number.",
                "type": "string"
              },
              "firstName": {
                "type": "string"
              },
              "fullstreet": {
                "description": "Name of street",
                "type": "string"
              },
              "houseNumber": {
                "description": "House number",
                "type": "string"
              },
              "lastName": {
                "type": "string"
              },
              "postcode": {
                "type": "string"
              },
              "telephone": {
                "type": "string"
              },
              "vatNr": {
                "type": "string"
              }
            },
            "required": [
              "city",
              "country",
              "firstName",
              "fullstreet",
              "lastName",
              "telephone"
            ],
            "type": "object"
          },
          "copies": {
            "type": "number",
            "description": "Amount of copies destined for the address."
          },
          "deliveryDate": {
            "type": "string",
            "description": "Delivery date when to receive this shipment."
          },
          "method": {
            "type": "string",
            "description": "Carrier method with which to send this shipment."
          },
          "price": {
            "type": "number"
          },
          "shipmentId": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "type": "integer"
              }
            ]
          }
        }
      },
      "ShippingPossibilitiesRequest": {
        "type": "object",
        "properties": {
          "item": {
            "type": "object",
            "properties": {
              "sku": {
                "type": "string",
                "description": "Uniquely identifying sku of ordered product."
              },
              "options": {
                "$ref": "#/components/schemas/ItemOptions"
              },
              "shipments": {
                "type": "array",
                "items": {
                  "$ref": "#/components/schemas/ItemShipment"
                }
              },
              "supplierCode": {
                "type": "string",
                "description": "Optional, determined automatically if not provided."
              },
              "deliveryPromise": {
                "description": "0 is standard delivery\n1 is insured delivery\n2 is premium insured delivery\n",
                "enum": [
                  0,
                  1,
                  2
                ],
                "type": "number"
              }
            },
            "required": [
              "sku",
              "options"
            ]
          },
          "address": {
            "type": "object",
            "properties": {
              "country": {
                "type": "string"
              },
              "postcode": {
                "type": "string"
              },
              "vatNr": {
                "type": "string"
              }
            },
            "required": [
              "country"
            ]
          },
          "dateFrom": {
            "type": "string"
          },
          "numberOfDays": {
            "type": "number"
          },
          "respectUrgency": {
            "type": "boolean",
            "description": "Optional, specifies whether to respect urgency when calculating the shipping possibilities.",
            "default": false
          },
          "respectDeliveryPromise": {
            "type": "boolean",
            "description": "Optional, specifies whether to respect delivery promise when calculating the shipping possibilities.",
            "default": false
          }
        },
        "required": [
          "item",
          "address"
        ]
      },
      "ShippingPossibilitiesResponse": {
        "type": "object",
        "properties": {
          "results": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "deliveryDate": {
                  "type": "string",
                  "description": "Delivery date in format YYYY-MM-DD."
                },
                "possibilities": {
                  "type": "array",
                  "items": {
                    "type": "object",
                    "required": [
                      "allowedDeliveryPromises",
                      "carrier",
                      "deliveryDate",
                      "pickupDate",
                      "price",
                      "reliability",
                      "submission",
                      "transitDuration",
                      "urgency"
                    ],
                    "properties": {
                      "allowedDeliveryPromises": {
                        "type": "array",
                        "items": {
                          "type": "number",
                          "enum": [
                            0,
                            1,
                            2
                          ]
                        }
                      },
                      "carrier": {
                        "type": "string"
                      },
                      "deliveryDate": {
                        "type": "string"
                      },
                      "latestDeliveryDates": {
                        "type": "object"
                      },
                      "method": {
                        "type": "string"
                      },
                      "pickupDate": {
                        "type": "string"
                      },
                      "price": {
                        "type": "object",
                        "required": [
                          "base",
                          "cost",
                          "urgency"
                        ],
                        "properties": {
                          "base": {
                            "type": "number"
                          },
                          "cost": {
                            "type": "number"
                          },
                          "urgency": {
                            "type": "number"
                          }
                        }
                      },
                      "reliability": {
                        "type": "number"
                      },
                      "submission": {
                        "type": "string"
                      },
                      "transitDuration": {
                        "type": "number"
                      },
                      "urgency": {
                        "type": "string"
                      }
                    }
                  }
                }
              }
            }
          },
          "supplierLocation": {
            "type": "object",
            "required": [
              "addressNumber",
              "city",
              "contactName",
              "country",
              "postalCode",
              "street"
            ],
            "properties": {
              "addressNumber": {
                "type": "string"
              },
              "city": {
                "type": "string"
              },
              "contactName": {
                "type": "string"
              },
              "country": {
                "type": "string"
              },
              "postalCode": {
                "type": "string"
              },
              "street": {
                "type": "string"
              }
            }
          }
        }
      },
      "Error": {
        "type": "object",
        "required": [
          "code",
          "message"
        ],
        "properties": {
          "code": {
            "type": "number",
            "description": "HTTP error code."
          },
          "message": {
            "type": "string",
            "description": "Human-readable error main message explaining what went wrong."
          }
        }
      }
    },
    "responses": {
      "BadRequestError": {
        "description": "Something is missing or wrong in the request. Check the returned message for more information.",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/Error"
            }
          }
        }
      },
      "InternalError": {
        "description": "Unexpected error, try again (later), and/or report to our development team if it persists.",
        "content": {
          "application/json": {
            "schema": {
              "$ref": "#/components/schemas/Error"
            }
          }
        }
      }
    }
  }
}
```