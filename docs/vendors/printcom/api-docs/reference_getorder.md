---
updatedAt: 2026-05-27T08:39:32.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Get order by ordernumber

Retrieves the order by the ordernumber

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
    "/orders/{orderNumber}": {
      "get": {
        "operationId": "GetOrder",
        "summary": "Get order by ordernumber",
        "description": "Retrieves the order by the ordernumber",
        "parameters": [
          {
            "in": "path",
            "name": "orderNumber",
            "schema": {
              "type": "string"
            },
            "required": true,
            "description": "Reference to the order"
          }
        ],
        "tags": [
          "Orders"
        ],
        "responses": {
          "200": {
            "description": "Status 200 Response",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/OrdersResponseModel"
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
    },
    "schemas": {
      "OrdersResponseModel": {
        "additionalProperties": false,
        "properties": {
          "page": {
            "title": "page",
            "type": "number"
          },
          "pagesize": {
            "title": "pagesize",
            "type": "number"
          },
          "results": {
            "items": {
              "additionalProperties": false,
              "properties": {
                "billingAddress": {
                  "additionalProperties": false,
                  "properties": {
                    "city": {
                      "title": "city",
                      "type": "string"
                    },
                    "cocNr": {
                      "title": "cocNr",
                      "type": "string"
                    },
                    "companyName": {
                      "title": "companyName",
                      "type": "string"
                    },
                    "country": {
                      "title": "country",
                      "type": "string"
                    },
                    "email": {
                      "title": "email",
                      "type": "string"
                    },
                    "extraAddressLine": {
                      "description": "Extra address line e.g. building number",
                      "title": "extraAddressLine",
                      "type": "string"
                    },
                    "firstName": {
                      "title": "firstName",
                      "type": "string"
                    },
                    "fullstreet": {
                      "description": "Name of the street",
                      "title": "fullstreet",
                      "type": "string"
                    },
                    "houseNumber": {
                      "description": "House number",
                      "title": "houseNumber",
                      "type": "string"
                    },
                    "lastName": {
                      "title": "lastName",
                      "type": "string"
                    },
                    "postcode": {
                      "title": "postcode",
                      "type": "string"
                    },
                    "telephone": {
                      "title": "telephone",
                      "type": "string"
                    },
                    "vatNr": {
                      "title": "vatNr",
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
                  "title": "billingAddress",
                  "type": "object"
                },
                "combinedShipmentDiscount": {
                  "title": "combinedShipmentDiscount",
                  "type": "number"
                },
                "created": {
                  "format": "date-time",
                  "title": "created",
                  "type": "string"
                },
                "customerEmail": {
                  "title": "customerEmail",
                  "type": "string"
                },
                "customerId": {
                  "title": "customerId",
                  "type": "number"
                },
                "customerReference": {
                  "title": "customerReference",
                  "type": "string"
                },
                "grandTotal": {
                  "title": "grandTotal",
                  "type": "number"
                },
                "id": {
                  "title": "id",
                  "type": "number"
                },
                "invoiceId": {
                  "title": "invoiceId",
                  "type": "string"
                },
                "items": {
                  "items": {
                    "additionalProperties": false,
                    "properties": {
                      "combinedShipmentDiscount": {
                        "title": "combinedShipmentDiscount",
                        "type": "number"
                      },
                      "customerEmail": {
                        "title": "customerEmail",
                        "type": "string"
                      },
                      "customerReference": {
                        "title": "customerReference",
                        "type": "string"
                      },
                      "deliveryPromise": {
                        "enum": [
                          0,
                          1,
                          2
                        ],
                        "title": "deliveryPromise",
                        "type": "number"
                      },
                      "deliveryPromisePrice": {
                        "title": "deliveryPromisePrice",
                        "type": "number"
                      },
                      "discountPercentage": {
                        "title": "discountPercentage",
                        "type": "number"
                      },
                      "name": {
                        "title": "name",
                        "type": "string"
                      },
                      "normalPrice": {
                        "title": "normalPrice",
                        "type": "number"
                      },
                      "options": {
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
                            "title": "copies",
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
                            "title": "urgency",
                            "type": "string"
                          }
                        },
                        "required": [
                          "copies",
                          "urgency"
                        ],
                        "title": "options",
                        "type": "object"
                      },
                      "orderId": {
                        "title": "orderId",
                        "type": "number"
                      },
                      "orderItemId": {
                        "title": "orderItemId",
                        "type": "number"
                      },
                      "orderItemNumber": {
                        "title": "orderItemNumber",
                        "type": "string"
                      },
                      "orderNumber": {
                        "title": "orderNumber",
                        "type": "number"
                      },
                      "printCoupon": {
                        "title": "printCoupon",
                        "type": "string"
                      },
                      "printjobId": {
                        "title": "printjobId",
                        "type": "string"
                      },
                      "productPrice": {
                        "title": "productPrice",
                        "type": "number"
                      },
                      "quantity": {
                        "title": "quantity",
                        "type": "number"
                      },
                      "reorderedOrderItemNumber": {
                        "title": "reorderedOrderItemNumber",
                        "type": "string"
                      },
                      "reprintCreditProduct": {
                        "title": "reprintCreditProduct",
                        "type": "number"
                      },
                      "reprintCreditShipping": {
                        "title": "reprintCreditShipping",
                        "type": "number"
                      },
                      "reprintOrderItemNumber": {
                        "title": "reprintOrderItemNumber",
                        "type": "string"
                      },
                      "salesPrice": {
                        "title": "salesPrice",
                        "type": "number"
                      },
                      "salesPriceInclTax": {
                        "title": "salesPriceInclTax",
                        "type": "number"
                      },
                      "senderAddress": {
                        "additionalProperties": false,
                        "properties": {
                          "city": {
                            "title": "city",
                            "type": "string"
                          },
                          "cocNr": {
                            "title": "cocNr",
                            "type": "string"
                          },
                          "companyName": {
                            "title": "companyName",
                            "type": "string"
                          },
                          "country": {
                            "title": "country",
                            "type": "string"
                          },
                          "email": {
                            "title": "email",
                            "type": "string"
                          },
                          "extraAddressLine": {
                            "description": "Extra address line e.g. building number",
                            "title": "extraAddressLine",
                            "type": "string"
                          },
                          "firstName": {
                            "title": "firstName",
                            "type": "string"
                          },
                          "fullstreet": {
                            "description": "Name of the street",
                            "title": "fullstreet",
                            "type": "string"
                          },
                          "houseNumber": {
                            "description": "House number",
                            "title": "houseNumber",
                            "type": "string"
                          },
                          "isDefaultAddress": {
                            "title": "isDefaultAddress",
                            "type": "boolean"
                          },
                          "lastName": {
                            "title": "lastName",
                            "type": "string"
                          },
                          "postcode": {
                            "title": "postcode",
                            "type": "string"
                          },
                          "stickySlipImageId": {
                            "title": "stickySlipImageId",
                            "type": "string"
                          },
                          "telephone": {
                            "title": "telephone",
                            "type": "string"
                          },
                          "vatNr": {
                            "title": "vatNr",
                            "type": "string"
                          }
                        },
                        "required": [
                          "city",
                          "country",
                          "firstName",
                          "fullstreet",
                          "lastName"
                        ],
                        "title": "senderAddress",
                        "type": "object"
                      },
                      "servicePrice": {
                        "title": "servicePrice",
                        "type": "number"
                      },
                      "shipments": {
                        "items": {
                          "additionalProperties": false,
                          "properties": {
                            "address": {
                              "additionalProperties": false,
                              "properties": {
                                "city": {
                                  "title": "city",
                                  "type": "string"
                                },
                                "cocNr": {
                                  "title": "cocNr",
                                  "type": "string"
                                },
                                "companyName": {
                                  "title": "companyName",
                                  "type": "string"
                                },
                                "country": {
                                  "title": "country",
                                  "type": "string"
                                },
                                "email": {
                                  "title": "email",
                                  "type": "string"
                                },
                                "extraAddressLine": {
                                  "description": "Extra address line e.g. building number",
                                  "title": "extraAddressLine",
                                  "type": "string"
                                },
                                "firstName": {
                                  "title": "firstName",
                                  "type": "string"
                                },
                                "fullstreet": {
                                  "description": "Name of the street",
                                  "title": "fullstreet",
                                  "type": "string"
                                },
                                "houseNumber": {
                                  "description": "House number",
                                  "title": "houseNumber",
                                  "type": "string"
                                },
                                "lastName": {
                                  "title": "lastName",
                                  "type": "string"
                                },
                                "postcode": {
                                  "title": "postcode",
                                  "type": "string"
                                },
                                "telephone": {
                                  "title": "telephone",
                                  "type": "string"
                                },
                                "vatNr": {
                                  "title": "vatNr",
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
                              "title": "address",
                              "type": "object"
                            },
                            "combinedShipmentDiscount": {
                              "title": "combinedShipmentDiscount",
                              "type": "number"
                            },
                            "combinedShipmentId": {
                              "title": "combinedShipmentId",
                              "type": "number"
                            },
                            "copies": {
                              "title": "copies",
                              "type": "number"
                            },
                            "deliveryDate": {
                              "title": "deliveryDate",
                              "type": "string"
                            },
                            "latestDeliveryDate": {
                              "title": "latestDeliveryDate",
                              "type": "string"
                            },
                            "method": {
                              "title": "method",
                              "type": "string"
                            },
                            "price": {
                              "title": "price",
                              "type": "number"
                            },
                            "shipmentId": {
                              "title": "shipmentId",
                              "anyOf": [
                                {
                                  "type": "string"
                                },
                                {
                                  "type": "integer"
                                }
                              ]
                            },
                            "tax": {
                              "title": "tax",
                              "type": "number"
                            }
                          },
                          "required": [
                            "address",
                            "copies"
                          ],
                          "type": "object"
                        },
                        "title": "shipments",
                        "type": "array"
                      },
                      "shippingPrice": {
                        "title": "shippingPrice",
                        "type": "number"
                      },
                      "sku": {
                        "title": "sku",
                        "type": "string"
                      },
                      "status": {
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
                        ],
                        "title": "status",
                        "type": "string"
                      },
                      "tax": {
                        "title": "tax",
                        "type": "number"
                      },
                      "supplierId": {
                        "title": "supplierId",
                        "type": "number"
                      }
                    },
                    "required": [
                      "customerEmail",
                      "name",
                      "normalPrice",
                      "options",
                      "orderId",
                      "orderItemId",
                      "orderItemNumber",
                      "orderNumber",
                      "productPrice",
                      "quantity",
                      "salesPrice",
                      "salesPriceInclTax",
                      "senderAddress",
                      "servicePrice",
                      "shipments",
                      "shippingPrice",
                      "sku",
                      "status",
                      "tax"
                    ],
                    "type": "object"
                  },
                  "title": "items",
                  "type": "array"
                },
                "orderDue": {
                  "title": "orderDue",
                  "type": "number"
                },
                "orderNumber": {
                  "title": "orderNumber",
                  "type": "string"
                },
                "orderTax": {
                  "title": "orderTax",
                  "type": "number"
                },
                "orderTotal": {
                  "title": "orderTotal",
                  "type": "number"
                },
                "paymentRef": {
                  "title": "paymentRef",
                  "type": "string"
                },
                "poNumber": {
                  "title": "poNumber",
                  "type": "string"
                },
                "shipments": {
                  "items": {
                    "additionalProperties": false,
                    "properties": {
                      "orderItemNumbers": {
                        "items": {
                          "type": "string"
                        },
                        "title": "orderItemNumbers",
                        "type": "array"
                      },
                      "shipmentId": {
                        "title": "shipmentId",
                        "type": "number"
                      },
                      "shipmentNumber": {
                        "title": "shipmentNumber",
                        "type": "string"
                      },
                      "tracks": {
                        "items": {
                          "additionalProperties": false,
                          "properties": {
                            "addressId": {
                              "title": "addressId",
                              "type": "string"
                            },
                            "combined": {
                              "title": "combined",
                              "type": "boolean"
                            },
                            "id": {
                              "title": "id",
                              "type": "number"
                            },
                            "reference": {
                              "title": "reference",
                              "type": "string"
                            },
                            "shipmentId": {
                              "title": "shipmentId",
                              "type": "number"
                            },
                            "trackUrl": {
                              "title": "trackUrl",
                              "type": "string"
                            }
                          },
                          "required": [
                            "addressId",
                            "combined",
                            "id",
                            "reference",
                            "shipmentId",
                            "trackUrl"
                          ],
                          "type": "object"
                        },
                        "title": "tracks",
                        "type": "array"
                      }
                    },
                    "required": [
                      "orderItemNumbers",
                      "shipmentId",
                      "shipmentNumber",
                      "tracks"
                    ],
                    "type": "object"
                  },
                  "title": "shipments",
                  "type": "array"
                },
                "shippingPrice": {
                  "title": "shippingPrice",
                  "type": "number"
                },
                "status": {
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
                  ],
                  "title": "status",
                  "type": "string"
                }
              },
              "required": [
                "created",
                "currency",
                "customerEmail",
                "grandTotal",
                "id",
                "items",
                "orderDue",
                "orderNumber",
                "orderTax",
                "orderTotal",
                "shippingPrice",
                "status"
              ],
              "type": "object"
            },
            "title": "results",
            "type": "array"
          },
          "total": {
            "title": "total",
            "type": "number"
          }
        },
        "required": [
          "page",
          "pagesize",
          "results",
          "total"
        ],
        "type": "object"
      }
    }
  }
}
```