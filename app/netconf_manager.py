from ncclient import manager
import getpass


def test_connection():
    host = input("Enter NETCONF host/IP: ").strip()
    username = input("Enter NETCONF username: ").strip()
    password = getpass.getpass("Enter NETCONF password: ")

    print("\nConnecting to NETCONF server...")

    try:
        with manager.connect(
            host=host,
            port=830,
            username=username,
            password=password,
            hostkey_verify=False,
            device_params={"name": "iosxe"},
            allow_agent=False,
            look_for_keys=False,
            timeout=30
        ) as device:

            print("\n================================")
            print("NETCONF CONNECTION SUCCESSFUL")
            print("================================")

            print("\nServer capabilities:")

            for capability in device.server_capabilities:
                print(capability)

    except Exception as e:
        print("\n================================")
        print("NETCONF CONNECTION FAILED")
        print("================================")
        print(f"Error: {e}")


if __name__ == "__main__":
    test_connection()