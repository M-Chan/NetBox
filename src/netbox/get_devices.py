import os

import dotenv
import pynetbox

dotenv.load_dotenv(".devcontainer/.env")

api_token = os.getenv("DLS-TOKEN")

nb = pynetbox.api(
    "https://netbox.diamond.ac.uk/",
    api_token,
)


def main():
    devices = nb.dcim.devices.all()

    for device in devices:
        print(device.serial)


if __name__ == "__main__":
    main()
