---
updatedAt: 2026-04-14T06:57:22.000Z
agentTools:
  projectIndex: https://developer.print.com/llms.txt
---

# Accounts & Authentication

Getting access to Print.com

## API keys

The easiest way to authenticate is to use API keys, which can be generated in your [user account](https://app.print.com/account/). Note: If you need a test account for our staging environment, please contact <joris.peters@print.com>.

Put the following key to your headers:

```json
authorization: "PrintApiKey [...]"
```

<br />

## Bearer tokens

Alternatively, a bearer token can be used that is valid for 168 hours.

You´ll need the credentials of an active customer to use authenticated endpoints. Log in via POST <https://api.print.com/login> and include the following JSON in the body of the request:

```json
{
  "credentials": {
    "password": "12345678",
    "username": "example@print.com"
  }
}
```

You will receive a JSON web token which you can set as the authorization header for authenticated endpoints.

headers: \{ authorization: "Bearer ea50120asdf..." }

Replace "ea50120asdf..." with the response from login.