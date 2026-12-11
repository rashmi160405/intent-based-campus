# Campus Role-Based Network Policy
# Defines the network characteristics of each campus group.

ROLE_POLICIES = {

    "FACULTY": {
        "role": "FACULTY",
        "priority": "HIGH",
        "bandwidth": "HIGH",
        "security_level": "HIGH",
        "internet_access": "FULL",
        "internal_access": "FULL",
        "network_purpose": "Staff and Academic Activities"
    },

    "LAB": {
        "role": "LAB",
        "priority": "HIGH",
        "bandwidth": "HIGH",
        "security_level": "HIGH",
        "internet_access": "FULL",
        "internal_access": "LAB RESOURCES",
        "network_purpose": "Practical and Laboratory Activities"
    },

    "STUDENT": {
        "role": "STUDENT",
        "priority": "MEDIUM",
        "bandwidth": "MEDIUM",
        "security_level": "MEDIUM",
        "internet_access": "FULL",
        "internal_access": "LIMITED",
        "network_purpose": "Academic Activities"
    },

    "GUEST": {
        "role": "GUEST",
        "priority": "LOW",
        "bandwidth": "LOW",
        "security_level": "MEDIUM",
        "internet_access": "INTERNET ONLY",
        "internal_access": "NONE",
        "network_purpose": "Visitor Access"
    }
}


def get_role_policy(role):
    """
    Return the network policy associated with a campus role.
    """

    role = role.strip().upper()

    return ROLE_POLICIES.get(role)


def is_valid_role(role):
    """
    Check whether the given role is one of the
    supported campus network roles.
    """

    role = role.strip().upper()

    return role in ROLE_POLICIES