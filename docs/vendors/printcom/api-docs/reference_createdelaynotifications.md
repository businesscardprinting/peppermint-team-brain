---
updatedAt: 2026-08-28T08:57:24.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Notify a delayed pickup date for one or more order items

Allowed only when the order item status is one of SENTTOSUPPLIER, ACCEPTEDBYSUPPLIER, PREPAREDFORPRINT, PRINTED, CUT, FINISHED, PACKED. newPickupDate must be after the current pickup date of that item. Valid items are created; invalid items are skipped and returned with an error. 200 if at least one notification was created, 400 if none were.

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
    "/order-items/delay-notifications": {
      "post": {
        "operationId": "CreateDelayNotifications",
        "summary": "Notify a delayed pickup date for one or more order items",
        "description": "Allowed only when the order item status is one of SENTTOSUPPLIER, ACCEPTEDBYSUPPLIER, PREPAREDFORPRINT, PRINTED, CUT, FINISHED, PACKED. newPickupDate must be after the current pickup date of that item. Valid items are created; invalid items are skipped and returned with an error. 200 if at least one notification was created, 400 if none were.",
        "tags": [
          "Orders"
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": [
                  "orderItemNumbers",
                  "newPickupDate",
                  "delayReason"
                ],
                "properties": {
                  "orderItemNumbers": {
                    "type": "array",
                    "minItems": 1,
                    "maxItems": 200,
                    "uniqueItems": true,
                    "items": {
                      "type": "string",
                      "example": "50000000-1"
                    }
                  },
                  "newPickupDate": {
                    "type": "string",
                    "format": "date-time",
                    "example": "2026-08-25T10:00:00.000Z"
                  },
                  "delayReason": {
                    "type": "string",
                    "enum": [
                      "NO_CAPACITY",
                      "NO_STOCK",
                      "ON_HOLD",
                      "REPRINT_LOST",
                      "REPRINT_QUALITY",
                      "MACHINE_ISSUE",
                      "OTHER"
                    ]
                  },
                  "delayReasonCustomText": {
                    "type": "string",
                    "description": "Required when delayReason is OTHER"
                  }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "At least one delay notification was created",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CreateDelayNotificationsResponse"
                }
              }
            }
          },
          "400": {
            "description": "No delay notification was created",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/CreateDelayNotificationsResponse"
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
      "DelayNotification": {
        "type": "object",
        "required": [
          "id",
          "orderItemId",
          "oldPickupDate",
          "newPickupDate",
          "delayReason",
          "delayReasonCustomText",
          "orderItemStatus",
          "supplierId"
        ],
        "properties": {
          "id": {
            "type": "number"
          },
          "orderItemId": {
            "type": "number"
          },
          "oldPickupDate": {
            "type": "string",
            "format": "date-time"
          },
          "newPickupDate": {
            "type": "string",
            "format": "date-time"
          },
          "delayReason": {
            "type": "string",
            "enum": [
              "NO_CAPACITY",
              "NO_STOCK",
              "ON_HOLD",
              "REPRINT_LOST",
              "REPRINT_QUALITY",
              "MACHINE_ISSUE",
              "OTHER"
            ]
          },
          "delayReasonCustomText": {
            "type": "string",
            "nullable": true,
            "description": "Present when delayReason is OTHER"
          },
          "orderItemStatus": {
            "type": "string",
            "description": "Order item status at the time of the notification",
            "enum": [
              "SENTTOSUPPLIER",
              "ACCEPTEDBYSUPPLIER",
              "PREPAREDFORPRINT",
              "PRINTED",
              "CUT",
              "FINISHED",
              "PACKED"
            ]
          },
          "supplierId": {
            "type": "string",
            "format": "uuid"
          }
        }
      },
      "CreateDelayNotificationsResponse": {
        "type": "object",
        "required": [
          "results"
        ],
        "properties": {
          "results": {
            "type": "array",
            "items": {
              "type": "object",
              "required": [
                "orderItemNumber"
              ],
              "properties": {
                "orderItemNumber": {
                  "type": "string"
                },
                "delayNotification": {
                  "$ref": "#/components/schemas/DelayNotification"
                },
                "error": {
                  "type": "string",
                  "description": "Present when this item was skipped"
                }
              }
            }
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