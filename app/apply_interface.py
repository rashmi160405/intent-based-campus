from ncclient import manager
import getpass
import re
import os

from netconf_xml_generator import generate_interface_xml
from metrics import verification_success


def apply_interface(parsed_intent):

    host = input("Enter NETCONF host/IP: ").strip()
    username = input("Enter NETCONF username: ").strip()
    password = getpass.getpass("Enter NETCONF password: ")

    # --------------------------------------------------
    # Get interface and campus role from parsed intent
    # --------------------------------------------------

    interface = parsed_intent["interface"]
    campus_name = parsed_intent["name"]

    # Get the detected campus role and policy
    role = parsed_intent.get("role", campus_name)
    role_policy = parsed_intent.get("role_policy")

    description = f"{campus_name} campus interface"

    # --------------------------------------------------
    # Display configuration request and role policy
    # --------------------------------------------------

    print("\n==========================================")
    print("       CAMPUS ROLE CONFIGURATION")
    print("==========================================")

    print(f"Interface        : {interface}")
    print(f"Campus Role      : {role}")
    print(f"Description      : {description}")

    if role_policy:

        print("\n---------- ROLE POLICY ----------")

        print(f"Priority         : {role_policy['priority']}")
        print(f"Bandwidth        : {role_policy['bandwidth']}")
        print(f"Security Level   : {role_policy['security_level']}")
        print(f"Internet Access  : {role_policy['internet_access']}")
        print(f"Internal Access  : {role_policy['internal_access']}")
        print(f"Network Purpose  : {role_policy['network_purpose']}")

    print("==========================================")

    confirmation = input(
        "\nApply this configuration? (yes/no): "
    ).strip().lower()

    if confirmation != "yes":

        print("\nConfiguration cancelled.")

        return False

    # --------------------------------------------------
    # Generate NETCONF XML dynamically
    # --------------------------------------------------

    xml = generate_interface_xml(
        interface,
        description
    )

    device = None

    try:

        # --------------------------------------------------
        # NETCONF CONNECTION
        # --------------------------------------------------

        print("\nConnecting to NETCONF server...")

        device = manager.connect(
            host=host,
            port=830,
            username=username,
            password=password,
            hostkey_verify=False,
            device_params={"name": "iosxe"},
            allow_agent=False,
            look_for_keys=False,
            timeout=30
        )

        print("NETCONF connection successful.")

        # --------------------------------------------------
        # APPLY CONFIGURATION
        # --------------------------------------------------

        print("\nSending interface configuration...")

        response = device.edit_config(
            target="running",
            config=xml
        )

        print("\n========== NETCONF RESPONSE ==========")
        print(response.xml)
        print("======================================")

        print("\nConfiguration successfully applied.")

        # --------------------------------------------------
        # READ-BACK VERIFICATION
        # --------------------------------------------------

        print("\nVerifying configuration...")

        # Extract interface number
        match = re.search(
            r"GigabitEthernet(\d+)",
            interface,
            re.IGNORECASE
        )

        if not match:

            print("\n✗ Could not determine interface number.")

            return False

        interface_number = match.group(1)

        # --------------------------------------------------
        # Create verification filter dynamically
        # --------------------------------------------------

        verification_filter = f"""
        <filter type="subtree"
            xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
            <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
                <interface>
                    <GigabitEthernet>
                        <name>{interface_number}</name>
                    </GigabitEthernet>
                </interface>
            </native>
        </filter>
        """

        verification = device.get_config(
            source="running",
            filter=verification_filter
        )

        print("\n========== VERIFIED CONFIGURATION ==========")
        print(verification.xml)
        print("============================================")

        # --------------------------------------------------
        # Verify intended configuration
        # --------------------------------------------------

        if description in verification.xml:

            print("\n✓ VERIFICATION PASSED")

            verification_success.inc()

            # --------------------------------------------------
            # Save latest successful intent
            # --------------------------------------------------

            latest_intent_file = os.path.join(
                os.path.dirname(os.path.dirname(__file__)),
                "latest_intent.txt"
            )

            with open(latest_intent_file, "w") as file:

                file.write(
                    f"{interface}|{description}"
                )

            # --------------------------------------------------
            # Display successful role information
            # --------------------------------------------------

            print("\n==========================================")
            print("       ROLE CONFIGURATION SUCCESS")
            print("==========================================")

            print(f"Campus Role      : {role}")

            if role_policy:

                print(f"Priority         : {role_policy['priority']}")
                print(f"Bandwidth        : {role_policy['bandwidth']}")
                print(f"Security Level   : {role_policy['security_level']}")
                print(f"Internet Access  : {role_policy['internet_access']}")
                print(f"Internal Access  : {role_policy['internal_access']}")
                print(f"Network Purpose  : {role_policy['network_purpose']}")

            print("==========================================")

            return True

        else:

            print("\n✗ VERIFICATION FAILED")

            return False

    except Exception as e:

        print("\nNETCONF configuration failed.")
        print(f"Error: {e}")

        if hasattr(e, "xml"):

            print("\n========== NETCONF ERROR ==========")
            print(e.xml)
            print("===================================")

        return False

    finally:

        if device is not None:

            device.close_session()

            print("\nNETCONF session closed.")


if __name__ == "__main__":

    print(
        "This module should be called through main.py "
        "with a parsed intent."
    )