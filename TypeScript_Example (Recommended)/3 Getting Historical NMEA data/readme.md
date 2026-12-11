# Query Njord Cloud Data with Viam SDK (TypeScript)

This example provides a starting point for retrieving and analysing historical Njord Cloud data programmatically using the Viam SDK.1

## What This Example Does

- Connects to the Viam API using API key credentials.
- Initializes the Viam `dataClient` for historical data queries.
- Executes a tabular data query using MQL.
- Executes a tabular data query using SQL.
- Limits the returned results to two records.
- Outputs the query responses to the console.
- Closes the Viam client connection when execution completes.

## Prerequisites

Before running this example, ensure you have:

- A Njord Cloud account.
- A Viam organization with access to the relevant data.
- A Viam API key ID and API key secret.
- Node.js installed.
- The `@viam/sdk` package installed.

## Queries

This example demonstrates two approaches to querying historical data.

### MQL Query

The MQL query retrieves up to two records:

```typescript
const mqlQuery = [
    { $limit: 2 },
];
```

The query is executed using:

```typescript
const mqlResponse = await dataClient.tabularDataByMQL(
    ORG_ID,
    mqlQuery,
);
```

### SQL Query

The SQL query retrieves up to two rows from the readings table:

```sql
SELECT * FROM readings LIMIT 2
```

The query is executed using:

```typescript
const sqlResponse = await dataClient.tabularDataBySQL(
    ORG_ID,
    sqlQuery,
);
```

Both query methods return tabular historical data from Viam organization that you link this code to.

## Expected Output

When the script executes successfully, the console output will resemble the following:

```text
Connected!
Created dataClient!

MQL query:
{ columns: [...], rows: [...] }

SQL query:
{ columns: [...], rows: [...] }

Done!
```

The actual column names and returned data depend on the historical readings stored in your Njord Cloud environment.
