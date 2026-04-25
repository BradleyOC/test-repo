const jsforce = require('jsforce');

async function connect() {
  const { SF_CLIENT_ID, SF_CLIENT_SECRET, SF_USERNAME, SF_PASSWORD, SF_SECURITY_TOKEN } = process.env;

  if (!SF_CLIENT_ID || !SF_CLIENT_SECRET || !SF_USERNAME || !SF_PASSWORD) {
    throw new Error('Missing required Salesforce credentials in environment variables.');
  }

  const conn = new jsforce.Connection({
    oauth2: {
      clientId: SF_CLIENT_ID,
      clientSecret: SF_CLIENT_SECRET,
      redirectUri: 'https://login.salesforce.com/services/oauth2/success',
    },
    loginUrl: 'https://login.salesforce.com',
  });

  const password = SF_SECURITY_TOKEN ? `${SF_PASSWORD}${SF_SECURITY_TOKEN}` : SF_PASSWORD;
  await conn.login(SF_USERNAME, password);

  console.log(`Connected to Salesforce as ${SF_USERNAME}`);
  return conn;
}

module.exports = { connect };
