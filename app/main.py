from intent_parser import parse_intent
from yang_generator import generate_network_plan
from intent_history import record_intent
from apply_interface import apply_interface

from metrics import (
    intent_requests,
    intent_success,
    intent_failure
)


def main():

    print("==========================================")
    print("   INTENT-BASED CAMPUS LAN MANAGEMENT")
    print("==========================================")

    print("\nExample intents:")
    print("1. Configure GigabitEthernet2 as the GUEST campus interface")
    print("2. Create VLAN 20 named GUEST")

    user_intent = input("\nEnter your network intent: ")

    # Count every intent request
    intent_requests.inc()

    # ------------------------------------------
    # STEP 1: PARSE INTENT
    # ------------------------------------------

    parsed_intent = parse_intent(user_intent)

    print("\n========== PARSED INTENT ==========")
    print(parsed_intent)

    if parsed_intent.get("action") == "unknown":

        intent_failure.inc()

        record_intent(
            user_intent,
            "FAILED",
            "Intent could not be understood."
        )

        print("\n✗ Could not understand the intent.")
        print("✗ INTENT FAILED")

        return

    # ------------------------------------------
    # STEP 2: GENERATE NETWORK PLAN
    # ------------------------------------------

    network_plan = generate_network_plan(parsed_intent)

    print("\n========== NETWORK PLAN ==========")
    print(network_plan)

    if network_plan is None:

        intent_failure.inc()

        record_intent(
            user_intent,
            "FAILED",
            "No network plan could be generated."
        )

        print("\n✗ No network plan could be generated.")
        print("✗ INTENT FAILED")

        return

    # ------------------------------------------
    # STEP 3: CHECK DEVICE CAPABILITY
    # ------------------------------------------

    if network_plan.get("status") == "unsupported_on_current_device":

        intent_failure.inc()

        record_intent(
            user_intent,
            "FAILED",
            "Operation not supported on current device."
        )

        print("\n==========================================")
        print("✗ INTENT UNDERSTOOD")
        print("✗ OPERATION NOT SUPPORTED ON CURRENT DEVICE")
        print("==========================================")

        print(
            "\nThe system understood the requested VLAN "
            "configuration, but the current Catalyst 8000V "
            "does not support this VLAN operation."
        )

        return

    # ------------------------------------------
    # STEP 4: APPLY CONFIGURATION THROUGH NETCONF
    # ------------------------------------------

    if network_plan.get("operation") == "configure_interface":

        print("\n========== NETCONF CONFIGURATION ==========")

        result = apply_interface(parsed_intent)

        # --------------------------------------
        # STEP 5: HANDLE RESULT
        # --------------------------------------

        if result:

            intent_success.inc()

            record_intent(
                user_intent,
                "SUCCESS",
                "Configuration applied and verification passed."
            )

            print("\n==========================================")
            print("✓ INTENT SUCCESSFULLY COMPLETED")
            print("==========================================")

        else:

            intent_failure.inc()

            record_intent(
                user_intent,
                "FAILED",
                "Configuration failed or verification failed."
            )

            print("\n==========================================")
            print("✗ INTENT FAILED")
            print("==========================================")

    else:

        intent_failure.inc()

        record_intent(
            user_intent,
            "FAILED",
            "Unsupported network operation."
        )

        print("\n==========================================")
        print("✗ UNSUPPORTED NETWORK OPERATION")
        print("==========================================")


if __name__ == "__main__":
    main()