import os

import dotenv
import pynetbox

dotenv.load_dotenv(".devcontainer/.env")

api_token = os.getenv("TEST-TOKEN")

nb = pynetbox.api(
    "https://netbox-test.diamond.ac.uk/",
    api_token,
)


def main():
    devices = list(nb.dcim.devices.all())
    no_of_devices = nb.dcim.devices.count()

    for device in devices:
        #     print(device.serial)
        # print(device.name)
        print(device.custom_fields["warranty_expiration"])

    print(f"No. of devices: {no_of_devices}")

    print(devices[0].custom_fields["warranty_expiration"])


if __name__ == "__main__":
    main()
