---
updatedAt: 2026-05-27T08:39:32.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Login

Login to retrieve an bearer token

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
    "/login": {
      "post": {
        "operationId": "Login",
        "deprecated": true,
        "summary": "Login",
        "description": "Login to retrieve an bearer token",
        "tags": [
          "Authentication"
        ],
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/LoginPostModel"
              },
              "examples": {
                "Login": {
                  "summary": "example login (fake credentials)",
                  "value": {
                    "credentials": {
                      "password": "your password",
                      "username": "your username"
                    }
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
                  "type": "string"
                }
              }
            }
          },
          "401": {
            "description": "Invalid credentials",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "requestId": {
                      "type": "string",
                      "title": "requestId"
                    },
                    "errorType": {
                      "type": "string",
                      "title": "errorType"
                    },
                    "errorMessage": {
                      "type": "string",
                      "title": "errorMessage"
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
    },
    "schemas": {
      "LoginPostModel": {
        "additionalProperties": false,
        "required": [
          "credentials"
        ],
        "properties": {
          "credentials": {
            "type": "object",
            "properties": {
              "password": {
                "title": "password",
                "type": "string"
              },
              "username": {
                "title": "username",
                "type": "string"
              }
            },
            "required": [
              "password",
              "username"
            ]
          }
        },
        "type": "object"
      }
    }
  }
}
```