import datetime
import os

import dotenv
import pynetbox

dotenv.load_dotenv(".devcontainer/.env")

api_token = os.getenv("TEST-TOKEN")

nb = pynetbox.api(
    "https://netbox-test.diamond.ac.uk/",
    api_token,
)

today = datetime.date.today()


def check_if_expiring_soon(expiry_date):
    expiry_date = datetime.datetime.strptime(expiry_date, "%Y-%m-%d").date()
    print(type(today), " ", today)
    print(type(expiry_date), " ", expiry_date)

    time_diff = int((expiry_date - today).days)
    print(f"Expiring in {time_diff} days")

    if time_diff <= 90:
        print("Expiring soon")


def main():
    devices = list(nb.dcim.devices.all())
    no_of_devices = nb.dcim.devices.count()

    for device in devices:
        #     print(device.serial)
        # print(device.name)
        device_expiry = device.custom_fields["warranty_expiration"]
        print(type(device_expiry))
        if device_expiry:
            check_if_expiring_soon(device_expiry)

    print(f"No. of devices: {no_of_devices}")


if __name__ == "__main__":
    main()
