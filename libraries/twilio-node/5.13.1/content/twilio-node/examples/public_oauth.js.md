---
title: "examples/public_oauth.js"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/examples/public_oauth.js
---

# `examples/public_oauth.js` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/examples/public_oauth.js

```js
var Twilio = require("../lib");

const clientId = process.env.OAUTH_CLIENT_ID;
const clientSecret = process.env.OAUTH_CLIENT_SECRET;
const accountSid = process.env.TWILIO_ACCOUNT_SID;

const clientCredentialProvider = new Twilio.ClientCredentialProviderBuilder()
  .setClientId(clientId)
  .setClientSecret(clientSecret)
  .build();

const client = new Twilio();
client.setCredentialProvider(clientCredentialProvider);
client.setAccountSid(accountSid);

const messageId = "SMXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX";
client
  .messages(messageId)
  .fetch()
  .then((message) => {
    console.log(message);
  })
  .catch((error) => {
    console.log(error);
  });
```
