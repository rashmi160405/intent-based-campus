import re

from role_policy import get_role_policy


VALID_ROLES = {
    "FACULTY",
    "LAB",
    "STUDENT",
    "GUEST"
}


def parse_intent(intent: str):

    intent = intent.strip()

    # --------------------------------------------------
    # VLAN intent
    # --------------------------------------------------

    vlan_pattern = re.search(
        r"create\s+vlan\s+(\d+)\s+named\s+([a-zA-Z0-9_-]+)",
        intent,
        re.IGNORECASE
    )

    if vlan_pattern:

        vlan_id = int(vlan_pattern.group(1))
        vlan_name = vlan_pattern.group(2)

        return {
            "action": "create_vlan",
            "vlan_id": vlan_id,
            "name": vlan_name
        }

    # --------------------------------------------------
    # Campus role / interface intent
    # --------------------------------------------------

    interface_pattern = re.search(
        r"(?:configure|make)\s+gigabitethernet\s*(\d+)"
        r"(?:\s+as\s+the|\s+as|\s+for|\s+the)\s+"
        r"([a-zA-Z0-9_-]+)"
        r"(?:\s+campus)?(?:\s+interface)?$",
        intent,
        re.IGNORECASE
    )

    if interface_pattern:

        interface_id = interface_pattern.group(1)
        role = interface_pattern.group(2).upper()

        # Check whether the role is supported
        if role not in VALID_ROLES:

            return {
                "action": "unknown",
                "message": f"Unsupported campus role: {role}"
            }

        # Get role policy
        role_policy = get_role_policy(role)

        return {
            "action": "configure_interface",
            "interface": f"GigabitEthernet{interface_id}",
            "name": role,
            "role": role,
            "role_policy": role_policy
        }

    # --------------------------------------------------
    # Unknown intent
    # --------------------------------------------------

    return {
        "action": "unknown",
        "message": "Intent could not be understood."
    }


if __name__ == "__main__":

    user_intent = input("Enter network intent: ")

    result = parse_intent(user_intent)

    print("\n========== PARSED INTENT ==========")
    print(result)
    print("===================================")