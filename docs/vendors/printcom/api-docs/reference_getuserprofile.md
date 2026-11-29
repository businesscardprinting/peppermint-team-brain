---
updatedAt: 2026-05-29T09:45:25.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Get authenticated user profile

Returns the current authenticated user's ID and associated supplier organizations. Requires a valid supplier org scope in the token.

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
    "/user/profile": {
      "get": {
        "operationId": "GetUserProfile",
        "summary": "Get authenticated user profile",
        "description": "Returns the current authenticated user's ID and associated supplier organizations. Requires a valid supplier org scope in the token.",
        "tags": [
          "Authentication"
        ],
        "responses": {
          "200": {
            "description": "Authenticated user profile",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/UserProfileResponse"
                }
              }
            }
          },
          "401": {
            "description": "Unauthorized"
          },
          "403": {
            "description": "Forbidden — no supplier org scope in token"
          }
        }
      }
    }
  },
  "components": {
    "schemas": {
      "UserProfileResponse": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string"
          },
          "organizationID": {
            "type": "string"
          },
          "organizations": {
            "type": "array",
            "items": {
              "type": "string"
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