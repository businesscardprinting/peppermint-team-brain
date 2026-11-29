---
updatedAt: 2026-05-27T08:39:32.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Place Order

Will place an order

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
    "/orders": {
      "post": {
        "operationId": "PlaceOrder",
        "summary": "Place Order",
        "description": "Will place an order",
        "tags": [
          "Orders"
        ],
        "parameters": [
          {
            "in": "header",
            "name": "pdc-request-source",
            "schema": {
              "type": "string"
            },
            "description": "Name of the third-party app that places an order via API"
          }
        ],
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/PlaceOrder"
              },
              "examples": {
                "PlaceOrderFile": {
                  "summary": "order with file",
                  "value": {
                    "items": [
                      {
                        "sku": "flyers",
                        "fileUrl": "https://assets.ctfassets.net/ez9mp376cw6o/400CEI7LHGZoUKkuF2gD55/0b23f88f1e81340851a70ae36b8bd6a6/Sample-PDF-A5.pdf",
                        "options": {
                          "printingmethod": "offset",
                          "copies": 7000,
                          "material": "135gr_gesatineerd_mc",
                          "size": "a5",
                          "printtype": "44",
                          "urgency": "standard",
                          "width": 148,
                          "height": 210
                        },
                        "shipments": {
                          "copies": 7000,
                          "method": "UPS_STANDARD"
                        }
                      }
                    ]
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
      },
      "Design": {
        "additionalProperties": false,
        "description": "A single design file with the number of copies to print",
        "required": [
          "fileUrl",
          "copies"
        ],
        "properties": {
          "fileUrl": {
            "description": "URL of the PDF for this design",
            "pattern": "^(http|https):\\/\\/",
            "title": "fileUrl",
            "type": "string"
          },
          "copies": {
            "description": "Number of copies for this design",
            "minimum": 1,
            "title": "copies",
            "type": "integer"
          }
        },
        "title": "Design",
        "type": "object"
      },
      "PlaceOrder": {
        "additionalProperties": false,
        "properties": {
          "billingAddress": {
            "additionalProperties": false,
            "description": "Billing address\nThe specified billingAddress.email will receive the invoice",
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
                "format": "email",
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
              "email",
              "firstName",
              "fullstreet",
              "lastName",
              "telephone"
            ],
            "title": "billingAddress",
            "type": "object"
          },
          "customerReference": {
            "description": "Personal reference on the entire order\nWill be displayed on invoice",
            "title": "customerReference",
            "type": "string"
          },
          "deDuplicationId": {
            "description": "De-duplication id\nIf the de-duplication id is already present for the customer, the previous order will be returned",
            "title": "deDuplicationId",
            "type": "string"
          },
          "items": {
            "description": "Items in this order",
            "items": {
              "additionalProperties": false,
              "properties": {
                "customerReference": {
                  "description": "Personal reference of order item",
                  "title": "customerReference",
                  "type": "string"
                },
                "approveDesign": {
                  "title": "approveDesign",
                  "type": "boolean",
                  "description": "Whether or not to approve the uploaded file. If false, requires explicit studio approval."
                },
                "deliveryPromise": {
                  "description": "Whether delivery promise is selected\nDefaults to false",
                  "enum": [
                    0,
                    1,
                    2
                  ],
                  "title": "deliveryPromise",
                  "type": "number"
                },
                "fileOptions": {
                  "additionalProperties": false,
                  "properties": {
                    "isProduction": {
                      "description": "Whether upload file is a production ready pdf not requiring extra processing",
                      "title": "isProduction",
                      "type": "boolean"
                    },
                    "autoscale": {
                      "description": "Autoscale behavior for uploaded files. Defaults to down when omitted.",
                      "title": "autoscale",
                      "type": "string",
                      "enum": [
                        "all",
                        "up",
                        "down",
                        "none"
                      ]
                    }
                  },
                  "required": [
                    "isProduction"
                  ],
                  "title": "fileOptions",
                  "type": "object"
                },
                "fileUrl": {
                  "description": "Optional file URL of pdf to be printed\nOrder will still be placed if this url wasn't available\nMutually exclusive with designs",
                  "pattern": "^(http|https):\\/\\/",
                  "title": "fileUrl",
                  "type": "string"
                },
                "designs": {
                  "description": "One file per design, with copies per design.\nMutually exclusive with fileUrl. When omitted, fileUrl is used.",
                  "items": {
                    "$ref": "#/components/schemas/Design"
                  },
                  "minItems": 1,
                  "title": "designs",
                  "type": "array"
                },
                "options": {
                  "additionalProperties": true,
                  "description": "Order item options",
                  "properties": {
                    "copies": {
                      "description": "Number of copies for this order item",
                      "minimum": 0,
                      "title": "copies",
                      "type": "integer"
                    },
                    "numberOfDesigns": {
                      "description": "Number of designs for this order item.\nInferred from designs.length when omitted and designs is provided.",
                      "minimum": 1,
                      "title": "numberOfDesigns",
                      "type": "integer"
                    },
                    "urgency": {
                      "description": "Urgency for how fast the order item needs to be produced\nPossible values: 'urgent', 'quick' or 'standard'",
                      "enum": [
                        "quick",
                        "standard",
                        "urgent"
                      ],
                      "title": "urgency",
                      "type": "string"
                    }
                  },
                  "required": [
                    "copies"
                  ],
                  "title": "options",
                  "type": "object"
                },
                "printCoupon": {
                  "description": "Optional coupon code for discounts",
                  "title": "printCoupon",
                  "type": "string"
                },
                "senderAddress": {
                  "additionalProperties": false,
                  "description": "Address that will be used as sender on packing slip",
                  "properties": {
                    "city": {
                      "title": "city",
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
                    },
                    "stickySlipImageUrl": {
                      "description": "Optional image URL of sticky slip logo",
                      "pattern": "^(http|https):\\/\\/",
                      "title": "stickySlipImageUrl",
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
                "shipments": {
                  "description": "Where the order item needs to be shipped\nMultiple addresses possible with different amounts of copies\nEach shipment has optional carrier method and delivery date which will be checked against the chosen options.urgency",
                  "items": {
                    "additionalProperties": false,
                    "properties": {
                      "address": {
                        "additionalProperties": false,
                        "description": "Shipping address",
                        "properties": {
                          "city": {
                            "title": "city",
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
                        "description": "Amount of copies destined for the address",
                        "minimum": 0,
                        "title": "copies",
                        "type": "integer"
                      },
                      "deliveryDate": {
                        "description": "Delivery date when to receive this shipment\nOptional, defaults to first possible delivery date without additional urgency costs",
                        "title": "deliveryDate",
                        "type": "string"
                      },
                      "method": {
                        "description": "Carrier method with which to send this shipment\nOptional, defaults to cheapest available",
                        "title": "method",
                        "type": "string"
                      },
                      "shippingLabelUrl": {
                        "title": "shippingLabelUrl",
                        "description": "Optional shipping label url to be used for this shipment\nIf supplied, shipment label PDF will be retrieved via given endpoint.\nAny method or estimated delivery date will be ignored.\nURL should be a publicly available HTTP(S) url. Values that will be replaced in the url address:\n- {numberOfPackages} will be replaced with the number of packages in this shipment"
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
                "sku": {
                  "description": "Uniquely identifying sku of ordered product",
                  "title": "sku",
                  "type": "string"
                },
                "accessories": {
                  "items": {
                    "properties": {
                      "customerReference": {
                        "description": "Personal reference of order item",
                        "title": "customerReference",
                        "type": "string"
                      },
                      "approveDesign": {
                        "title": "approveDesign",
                        "type": "boolean",
                        "description": "Whether or not to approve the uploaded file. If false, requires explicit studio approval."
                      },
                      "deliveryPromise": {
                        "description": "Whether delivery promise is selected\nDefaults to false",
                        "enum": [
                          0,
                          1,
                          2
                        ],
                        "title": "deliveryPromise",
                        "type": "number"
                      },
                      "fileOptions": {
                        "additionalProperties": false,
                        "properties": {
                          "isProduction": {
                            "description": "Whether upload file is a production ready pdf not requiring extra processing",
                            "title": "isProduction",
                            "type": "boolean"
                          },
                          "autoscale": {
                            "description": "Autoscale behavior for uploaded files. Defaults to down when omitted.",
                            "title": "autoscale",
                            "type": "string",
                            "enum": [
                              "all",
                              "up",
                              "down",
                              "none"
                            ]
                          }
                        },
                        "required": [
                          "isProduction"
                        ],
                        "title": "fileOptions",
                        "type": "object"
                      },
                      "fileUrl": {
                        "description": "Optional file URL of pdf to be printed\nOrder will still be placed if this url wasn't available\nMutually exclusive with designs",
                        "pattern": "^(http|https):\\/\\/",
                        "title": "fileUrl",
                        "type": "string"
                      },
                      "designs": {
                        "description": "One file per design, with copies per design.\nMutually exclusive with fileUrl. When omitted, fileUrl is used.",
                        "items": {
                          "$ref": "#/components/schemas/Design"
                        },
                        "minItems": 1,
                        "title": "designs",
                        "type": "array"
                      },
                      "options": {
                        "additionalProperties": true,
                        "description": "Order item options",
                        "properties": {
                          "copies": {
                            "description": "Number of copies for this order item",
                            "minimum": 0,
                            "title": "copies",
                            "type": "integer"
                          },
                          "numberOfDesigns": {
                            "description": "Number of designs for this order item.\nInferred from designs.length when omitted and designs is provided.",
                            "minimum": 1,
                            "title": "numberOfDesigns",
                            "type": "integer"
                          },
                          "urgency": {
                            "description": "Urgency for how fast the order item needs to be produced\nPossible values: 'urgent', 'quick' or 'standard'",
                            "enum": [
                              "quick",
                              "standard",
                              "urgent"
                            ],
                            "title": "urgency",
                            "type": "string"
                          }
                        },
                        "required": [
                          "copies"
                        ],
                        "title": "options",
                        "type": "object"
                      },
                      "printCoupon": {
                        "description": "Optional coupon code for discounts",
                        "title": "printCoupon",
                        "type": "string"
                      },
                      "senderAddress": {
                        "additionalProperties": false,
                        "description": "Address that will be used as sender on packing slip",
                        "properties": {
                          "city": {
                            "title": "city",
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
                            "description": "Name of street including house number",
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
                          "lastName"
                        ],
                        "title": "senderAddress",
                        "type": "object"
                      },
                      "shipments": {
                        "description": "Where the order item needs to be shipped\nMultiple addresses possible with different amounts of copies\nEach shipment has optional carrier method and delivery date which will be checked against the chosen options.urgency",
                        "items": {
                          "additionalProperties": false,
                          "properties": {
                            "address": {
                              "additionalProperties": false,
                              "description": "Shipping address",
                              "properties": {
                                "city": {
                                  "title": "city",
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
                                  "description": "Name of street including house number",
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
                              "description": "Amount of copies destined for the address",
                              "minimum": 0,
                              "title": "copies",
                              "type": "integer"
                            },
                            "deliveryDate": {
                              "description": "Delivery date when to receive this shipment\nOptional, defaults to first possible delivery date without additional urgency costs",
                              "title": "deliveryDate",
                              "type": "string"
                            },
                            "method": {
                              "description": "Carrier method with which to send this shipment\nOptional, defaults to cheapest available",
                              "title": "method",
                              "type": "string"
                            },
                            "shippingLabelUrl": {
                              "title": "shippingLabelUrl",
                              "description": "Optional shipping label url to be used for this shipment\nIf supplied, shipment label PDF will be retrieved via given endpoint.\nAny method or estimated delivery date will be ignored.\nURL should be a publicly available HTTP(S) url. Values that will be replaced in the url address:\n- {numberOfPackages} will be replaced with the number of packages in this shipment"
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
                      "sku": {
                        "description": "Uniquely identifying sku of ordered product",
                        "title": "sku",
                        "type": "string"
                      },
                      "accessoryId": {
                        "description": "Accessory id",
                        "title": "accessoryId",
                        "type": "string"
                      }
                    },
                    "required": [
                      "options",
                      "shipments",
                      "sku",
                      "accessoryId"
                    ],
                    "type": "object"
                  },
                  "description": "Product accessories to be added to as the separate order items",
                  "type": "array"
                }
              },
              "required": [
                "options",
                "shipments",
                "sku"
              ],
              "type": "object"
            },
            "title": "items",
            "type": "array"
          },
          "poNumber": {
            "description": "Purchase Order number for customer's administration",
            "title": "poNumber",
            "type": "string"
          }
        },
        "required": [
          "items"
        ],
        "type": "object"
      }
    }
  }
}
```