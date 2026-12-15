import asyncio
from pprint import pprint

from viam.rpc.dial import DialOptions, Credentials
from viam.app.viam_client import ViamClient

from dotenv import load_dotenv
import os

from viam.components.generic import Generic
from viam.robot.client import RobotClient


# Check if .env file exists and load it
if not os.path.exists(".env"):
    raise Exception("No .env file found")
load_dotenv()


# Connect to the Viam API
async def connect() -> ViamClient:
    print("connecting to client...")
    dial_options = DialOptions(
        credentials=Credentials(
            type="api-key",
            payload=os.getenv("API_KEY_SECRET"),
        ),
        auth_entity=os.getenv("API_KEY_ID"),
    )
    response = await ViamClient.create_from_dial_options(dial_options)
    print("connected to client!")
    return response

async def connectToRobot(api_key, api_key_id, robot_address):
    print("connecting to robot...")
    opts = RobotClient.Options.with_api_key( 
        api_key=api_key,
        api_key_id=api_key_id
    )
    response = await RobotClient.at_address(robot_address, opts)
    print("connected to robot!")
    return response

# Main function
async def main():
    # setup
    robot_client = await connectToRobot( os.getenv("API_KEY_SECRET") , os.getenv("API_KEY_ID") , os.getenv("MACHINE_ADDRESS") )

    try:
        await handle_switch_call(robot_client)
    except Exception as e:
        pprint(e)

    await robot_client.close()


async def handle_switch_call(robot_client):

    sender_component = Generic.from_robot(robot=robot_client, name="sender")
    # NOTE: This will change the state of boat switches && all of this is case sensitive.
    command = {
        "pgn": 127502,
        "src": 255,
        "fields" : {
            "Instance": 1,
            "Switch1": "On", # set switch to on
            "Switch2": "Off", # set switch to off
            # "Switch3": "0x11", # no action
        }
    }
    print("Sending command...")
    result = await sender_component.do_command(command)
    print("\nresult:")
    pprint(result) # we want {'sent': True}


if __name__ == "__main__":
    asyncio.run(main())
