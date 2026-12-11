def generate_vlan_xml(vlan_id, vlan_name):
    xml = f"""
<config xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
    <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
        <vlan>
            <vlan-list xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-vlan">
                <id>{vlan_id}</id>
                <name>{vlan_name}</name>
            </vlan-list>
        </vlan>
    </native>
</config>
"""
    return xml.strip()


def generate_interface_xml(interface_name, description):

    interface_number = interface_name.replace("GigabitEthernet", "")

    xml = f"""
<config xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
    <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
        <interface>
            <GigabitEthernet>
                <name>{interface_number}</name>
                <description>{description}</description>
            </GigabitEthernet>
        </interface>
    </native>
</config>
"""

    return xml.strip()


if __name__ == "__main__":

    interface_xml = generate_interface_xml(
        "GigabitEthernet2",
        "GUEST campus interface"
    )

    print("========== GENERATED NETCONF XML ==========")
    print(interface_xml)
    print("===========================================")