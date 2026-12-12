---
title: "examples/orgs_api.js"
source_url: https://github.com/twilio/twilio-node/blob/5.13.1/examples/orgs_api.js
---

# `examples/orgs_api.js` (twilio/twilio-node 5.13.1)

Verbatim source file, wrapped in Markdown so it can be searched. Source: https://github.com/twilio/twilio-node/blob/5.13.1/examples/orgs_api.js

```js
"use strict";
var Twilio = require("../lib");

const clientId = process.env.ORGS_CLIENT_ID;
const clientSecret = process.env.ORGS_CLIENT_SECRET;
const accountSid = process.env.TWILIO_ACCOUNT_SID;
const organizationSid = process.env.TWILIO_ORG_SID;

const orgsCredentialProvider = new Twilio.OrgsCredentialProviderBuilder()
  .setClientId(clientId)
  .setClientSecret(clientSecret)
  .build();

const client = new Twilio();
client.setCredentialProvider(orgsCredentialProvider);
client.setAccountSid(accountSid);

client.previewIam
  .organization(organizationSid)
  .accounts.list()
  .then((accounts) => {
    console.log(accounts);
  })
  .catch((error) => {
    console.log(error);
  });

client.previewIam
  .organization(organizationSid)
  .accounts(accountSid)
  .fetch()
  .then((account) => {
    console.log(account);
  })
  .catch((error) => {
    console.log(error);
  });
```
