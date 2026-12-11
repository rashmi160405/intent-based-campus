from role_policy import get_role_policy


def generate_network_plan(intent):

    # --------------------------------------------------
    # Interface configuration with campus role
    # --------------------------------------------------

    if intent.get("action") == "configure_interface":

        interface = intent["interface"]
        role = intent["role"]

        # Get the policy associated with the role
        role_policy = get_role_policy(role)

        if role_policy is None:
            return None

        return {
            "operation": "configure_interface",

            "interface": interface,

            "role": role,

            "description": f"{role} campus interface",

            "policy": role_policy,

            "status": "planned"
        }

    # --------------------------------------------------
    # VLAN intent
    # --------------------------------------------------

    if intent.get("action") == "create_vlan":

        return {
            "operation": "create_vlan",
            "vlan_id": intent["vlan_id"],
            "vlan_name": intent["name"],
            "status": "unsupported_on_current_device"
        }

    # --------------------------------------------------
    # Unknown operation
    # --------------------------------------------------

    return None