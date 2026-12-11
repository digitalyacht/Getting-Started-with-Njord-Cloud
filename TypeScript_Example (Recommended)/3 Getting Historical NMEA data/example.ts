import * as VIAM from "@viamrobotics/sdk";

// configuration, replace this with env use
const API_KEY_ID = "EDIT THIS";
const API_KEY_SECRET = "EDIT THIS";
const ORG_ID = "EDIT THIS";

// queries
const mqlQuery = [
    { $limit: 2 },
];
const sqlQuery = "SELECT * FROM readings LIMIT 2";

// connect to the VIAM API
async function connect(): Promise<VIAM.ViamClient> {
    const opts: VIAM.ViamClientOptions = {
        credentials: {
        type: "api-key",
        authEntity: API_KEY_ID,
        payload: API_KEY_SECRET,
        },
    };
    return await VIAM.createViamClient(opts);
}

async function main(): Promise<void> {

    if(API_KEY_ID == API_KEY_SECRET || API_KEY_ID == ORG_ID || API_KEY_SECRET == ORG_ID ) {
        alert("Please update the keys in the code")
    }

    let viamClient: VIAM.ViamClient | undefined = undefined;

    try {
        // setup
        viamClient = await connect();
        console.log("Connected!");
        const dataClient = viamClient.dataClient; // we use dataClient for historical queries
        console.log("Created dataClient!");

        // MQL
        const mqlResponse = await dataClient.tabularDataByMQL(
            ORG_ID,
            mqlQuery,
        );
        console.log("MQL query:");
        console.log(mqlResponse);

        // SQL
        const sqlResponse = await dataClient.tabularDataBySQL(
            ORG_ID,
            sqlQuery,
        );
        console.log("SQL query:");
        console.log(sqlResponse);

    } catch (error) {
        console.error("Error querying Viam data:", error);
    }
    
    console.log("Done!");
}

main();