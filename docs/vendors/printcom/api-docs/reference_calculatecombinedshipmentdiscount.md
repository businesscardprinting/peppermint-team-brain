---
updatedAt: 2026-05-27T08:39:32.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# /shipping/combined-shipment

Calculates combined shipment discount.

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
    "/shipping/combined-shipment": {
      "post": {
        "tags": [
          "CombinedShipment"
        ],
        "operationId": "CalculateCombinedShipmentDiscount",
        "description": "Calculates combined shipment discount.",
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/CombinedShipmentRequest"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Combined shipment discount.",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CombinedShipmentResponse"
                }
              }
            }
          },
          "400": {
            "$ref": "#/components/responses/BadRequestError"
          },
          "404": {
            "description": "Supplier not found for the provided supplierId.",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "message": {
                      "type": "string",
                      "example": "Supplier not found: 4e618ff1-f5a5-409c-85d0-7d50e2cbb2af"
                    }
                  }
                }
              }
            }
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
      "ItemStatus": {
        "type": "string",
        "description": "Order item status.",
        "enum": [
          "ACCEPTEDBYSUPPLIER",
          "CANCELEDBYSUPPLIER",
          "CANCELEDBYUSER",
          "CUT",
          "DELIVERED",
          "DESIGNADDED",
          "DESIGNCONFIRMED",
          "DESIGNREJECTED",
          "DESIGNWARNING",
          "DRAFT",
          "FINISHED",
          "INTRANSIT",
          "MANUALCHECK",
          "ERROR",
          "WAITINGFORPAYMENT",
          "ORDERRECEIVED",
          "PACKED",
          "POSSIBLYDELAYED",
          "PREPAREDFORPRINT",
          "PRINTED",
          "QUALITYAPPROVED",
          "QUALITYREJECTED",
          "READYFORPRODUCTION",
          "REFUSEDBYSUPPLIER",
          "RETURNED",
          "RETURNREQUESTED",
          "SENTTOSUPPLIER",
          "SHIPPED"
        ]
      },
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
      "CombinedShipmentRequest": {
        "type": "object",
        "required": [
          "requestItems"
        ],
        "properties": {
          "requestItems": {
            "type": "array",
            "minItems": 1,
            "items": {
              "$ref": "#/components/schemas/CombinedShipmentRequestItem"
            }
          }
        }
      },
      "CombinedShipmentRequestItem": {
        "type": "object",
        "required": [
          "sku",
          "options",
          "shipments",
          "supplierId",
          "pickupDate"
        ],
        "properties": {
          "itemId": {
            "type": "string"
          },
          "sku": {
            "type": "string",
            "description": "Uniquely identifying sku of ordered product."
          },
          "options": {
            "$ref": "#/components/schemas/ItemOptions"
          },
          "shipments": {
            "type": "array",
            "minItems": 1,
            "items": {
              "$ref": "#/components/schemas/ItemShipment"
            }
          },
          "supplierId": {
            "type": "string",
            "format": "uuid",
            "description": "The UUID of the supplier. Obtain this from the price calculation endpoint (`supplier_id` field in the response). Exactly one of `supplierId` or `supplierCode` must be provided per item.\n"
          },
          "supplierCode": {
            "type": "string",
            "deprecated": true,
            "description": "Deprecated. Use `supplierId` instead. Exactly one of `supplierId` or `supplierCode` must be provided per item.\n"
          },
          "pickupDate": {
            "type": "string"
          },
          "status": {
            "$ref": "#/components/schemas/ItemStatus"
          },
          "reprintOrderItemNumber": {
            "type": "string"
          },
          "accessories": {
            "type": "array",
            "items": {
              "type": "object",
              "required": [
                "itemId"
              ],
              "properties": {
                "itemId": {
                  "type": "string"
                }
              }
            }
          }
        }
      },
      "CombinedShipmentResponse": {
        "required": [
          "requestItems",
          "canBeCombined"
        ],
        "properties": {
          "requestItems": {
            "type": "array",
            "items": {
              "required": [
                "itemId",
                "sku",
                "status",
                "options",
                "shipments",
                "canCombineWith",
                "deliveryPromise"
              ],
              "properties": {
                "itemId": {
                  "type": "string"
                },
                "sku": {
                  "type": "string",
                  "description": "Uniquely identifying sku of ordered product."
                },
                "status": {
                  "$ref": "#/components/schemas/ItemStatus"
                },
                "options": {
                  "$ref": "#/components/schemas/ItemOptions"
                },
                "shipments": {
                  "type": "array",
                  "items": {
                    "allOf": [
                      {
                        "$ref": "#/components/schemas/ItemShipment"
                      },
                      {
                        "type": "object",
                        "required": [
                          "price",
                          "combinedShipmentDiscount"
                        ],
                        "properties": {
                          "combinedShipmentDiscount": {
                            "type": "number"
                          },
                          "groupId": {
                            "type": "number"
                          }
                        }
                      }
                    ]
                  }
                },
                "combinedShipmentDiscount": {
                  "type": "number",
                  "minimum": 0
                },
                "canCombineWith": {
                  "type": "array",
                  "items": {
                    "type": "string",
                    "description": "The SKU of the product that it can be combined with."
                  }
                },
                "deliveryPromise": {
                  "enum": [
                    0,
                    1,
                    2
                  ],
                  "type": "number"
                }
              }
            }
          },
          "canBeCombined": {
            "type": "boolean",
            "description": "Tells whether items can be combined or not. If it is false then the reason field must contain details."
          },
          "reason": {
            "type": "string",
            "description": "Contains the reason why items cannot be combined."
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