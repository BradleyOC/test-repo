const QUERIES = {
  accounts: {
    label: 'Accounts',
    filename: 'accounts.csv',
    soql: `
      SELECT
        Id, Name, Type, Industry,
        BillingStreet, BillingCity, BillingState, BillingPostalCode, BillingCountry,
        Phone, Website, AnnualRevenue, NumberOfEmployees,
        OwnerId, Owner.Name,
        CreatedDate, LastModifiedDate
      FROM Account
      ORDER BY LastModifiedDate DESC
    `,
  },

  contacts: {
    label: 'Contacts',
    filename: 'contacts.csv',
    soql: `
      SELECT
        Id, FirstName, LastName, Email, Phone, MobilePhone,
        Title, Department, AccountId, Account.Name,
        MailingStreet, MailingCity, MailingState, MailingPostalCode, MailingCountry,
        LeadSource, OwnerId, Owner.Name,
        CreatedDate, LastModifiedDate
      FROM Contact
      ORDER BY LastModifiedDate DESC
    `,
  },

  opportunities: {
    label: 'Opportunities',
    filename: 'opportunities.csv',
    soql: `
      SELECT
        Id, Name, AccountId, Account.Name,
        StageName, Amount, CloseDate, Probability,
        Type, LeadSource, ForecastCategory,
        OwnerId, Owner.Name,
        CreatedDate, LastModifiedDate
      FROM Opportunity
      ORDER BY LastModifiedDate DESC
    `,
  },

  tasks: {
    label: 'Tasks (Activities)',
    filename: 'tasks.csv',
    soql: `
      SELECT
        Id, Subject, Status, Priority, Type,
        ActivityDate, WhoId, Who.Name, WhatId, What.Name,
        Description, IsHighPriority, IsClosed,
        OwnerId, Owner.Name,
        CreatedDate, LastModifiedDate
      FROM Task
      ORDER BY LastModifiedDate DESC
    `,
  },

  events: {
    label: 'Events (Activities)',
    filename: 'events.csv',
    soql: `
      SELECT
        Id, Subject, Type,
        StartDateTime, EndDateTime, DurationInMinutes,
        WhoId, Who.Name, WhatId, What.Name,
        Description, Location, IsAllDayEvent,
        OwnerId, Owner.Name,
        CreatedDate, LastModifiedDate
      FROM Event
      ORDER BY LastModifiedDate DESC
    `,
  },
};

function getQueries(objectNames) {
  if (objectNames === 'all') {
    return Object.values(QUERIES);
  }

  const selected = [];
  for (const name of objectNames) {
    if (name === 'activities') {
      selected.push(QUERIES.tasks, QUERIES.events);
    } else if (QUERIES[name]) {
      selected.push(QUERIES[name]);
    } else {
      console.warn(`Unknown object: "${name}" — skipping.`);
    }
  }
  return selected;
}

module.exports = { getQueries };
