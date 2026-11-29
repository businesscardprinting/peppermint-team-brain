---
updatedAt: 2026-05-27T08:39:41.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Post shipment

This endpoint will create and return a shipment for the given order item number.

# OpenAPI definition

```json
{
  "openapi": "3.0.3",
  "info": {
    "title": "Print.com Partners API",
    "version": "1.0.0"
  },
  "servers": [
    {
      "url": "https://eagerapi.print.com",
      "description": "Production"
    }
  ],
  "security": [
    {
      "bearerAuth": []
    }
  ],
  "paths": {
    "/order-items/shipment": {
      "post": {
        "operationId": "PostShipment",
        "summary": "Post shipment",
        "description": "This endpoint will create and return a shipment for the given order item number.",
        "tags": [
          "Shipping"
        ],
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/PostShipmentRequestBody"
              },
              "examples": {
                "PostShipment": {
                  "summary": "order with file",
                  "value": {
                    "orderItemNumber": "50000000-1",
                    "orderItemId": 123,
                    "shipment": {
                      "address": {
                        "city": "Deventer",
                        "companyName": "Print.com",
                        "country": "NL",
                        "email": "janedoe@print.com",
                        "firstName": "Jane",
                        "lastName": "Doe",
                        "fullstreet": "Teugseweg 18a",
                        "id": 12345,
                        "postcode": "7418AM",
                        "telephone": "+31887511111"
                      },
                      "addressId": 12345,
                      "combinedShipmentDiscount": 0,
                      "combinedShipmentId": null,
                      "combinedShipments": [],
                      "copies": 500,
                      "deliveryDate": "2022-10-01 17:00:00",
                      "latestDeliveryDate": "2022-10-03 17:00:00",
                      "loading": true,
                      "method": "DHP_EUROPLUS",
                      "orderItemsWithSameShippingAddress": [],
                      "package": {
                        "box": {
                          "code": "pc_a4_laag_15",
                          "height": 15,
                          "length": 30.5,
                          "packingInstruction": "BOX",
                          "weight": 3,
                          "width": 22
                        },
                        "numberOfPackages": 1,
                        "totalWeight": 3
                      }
                    },
                    "pickedUpBy": null,
                    "reference": "1c4452f0-40c8-11ed-87dd-ed23fb77cbb3",
                    "shipmentId": 555,
                    "storageLocation": null,
                    "tax": 1.25,
                    "tracks": [],
                    "combinedShipment": [],
                    "manualShipment": false,
                    "ordersToCombine": [],
                    "trackAndTrace": "https://your-track-and-trace.here"
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Status 200 Response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/PostShipmentResponseBody"
                }
              }
            }
          }
        }
      }
    }
  },
  "components": {
    "schemas": {
      "PostShipmentRequestBody": {
        "type": "object",
        "required": [
          "orderItemNumber",
          "shipment"
        ],
        "properties": {
          "orderItemNumber": {
            "type": "string",
            "description": "The order item number of the order item to create a shipment for."
          },
          "shipment": {
            "type": "object",
            "description": "The shipment object",
            "properties": {
              "address": {
                "type": "object",
                "properties": {
                  "city": {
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
                  "fistName": {
                    "type": "string"
                  },
                  "fullstreet": {
                    "type": "string"
                  },
                  "id": {
                    "type": "number"
                  },
                  "lastName": {
                    "type": "string"
                  },
                  "postcode": {
                    "type": "string"
                  },
                  "telephone": {
                    "type": "string"
                  }
                }
              },
              "addressId": {
                "type": "number"
              },
              "combinedShipmentId": {
                "type": "number"
              },
              "combinedShipments": {
                "type": "array",
                "items": {
                  "type": "number"
                }
              },
              "combinedShipmentDiscount": {
                "type": "number"
              },
              "copies": {
                "type": "number"
              },
              "deliveryDate": {
                "type": "string",
                "format": "date-time"
              },
              "latestDeliveryDate": {
                "type": "string",
                "format": "date-time"
              },
              "method": {
                "type": "string"
              },
              "orderItemsWithSameShippingAddress": {
                "type": "array",
                "items": {
                  "type": "string"
                }
              },
              "package": {
                "type": "object",
                "properties": {
                  "box": {
                    "type": "object",
                    "properties": {
                      "code": {
                        "type": "string"
                      },
                      "height": {
                        "type": "number"
                      },
                      "length": {
                        "type": "number"
                      },
                      "packingInstruction": {
                        "type": "string"
                      },
                      "type": {
                        "type": "string"
                      },
                      "weight": {
                        "type": "number"
                      },
                      "width": {
                        "type": "number"
                      }
                    }
                  },
                  "numberOfPackages": {
                    "type": "number"
                  },
                  "totalWeight": {
                    "type": "number"
                  }
                }
              },
              "pickedUpBy": {
                "type": "string"
              },
              "reference": {
                "type": "string"
              },
              "shipmentId": {
                "type": "number"
              },
              "storageLocation": {
                "type": "string"
              },
              "tax": {
                "type": "number"
              }
            }
          },
          "trackAndTrace": {
            "type": "string",
            "description": "Add this to the request if you want to use your own track and trace URL. Note: manualShipment must be set to true."
          },
          "manualShipment": {
            "type": "boolean",
            "description": "Manual shipment"
          }
        }
      },
      "PostShipmentResponseBody": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "track": {
            "type": "object",
            "properties": {
              "parent_id": {
                "type": "number"
              },
              "order_id": {
                "type": "number"
              },
              "carrier_code": {
                "type": "string"
              },
              "track_number": {
                "type": "string",
                "format": "url"
              },
              "title": {
                "type": "string"
              },
              "created_at": {
                "type": "string",
                "format": "date-time"
              },
              "updated_at": {
                "type": "string",
                "format": "date-time"
              }
            }
          },
          "method": {
            "type": "string"
          },
          "language": {
            "type": "string"
          }
        }
      }
    },
    "securitySchemes": {
      "bearerAuth": {
        "type": "http",
        "scheme": "bearer",
        "bearerFormat": "JWT",
        "description": "JWT access token. Pass as `Authorization: Bearer <token>`. Alternatively use `Authorization: PrintApiKey <key>` for API key auth."
      }
    }
  },
  "x-readme": {
    "explorer-enabled": true,
    "proxy-enabled": true
  }
}
```