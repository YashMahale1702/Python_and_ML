import xml.etree.ElementTree as ET


def find_open_ports_in_arxml(file_path):
    namespace = "{http://autosar.org/schema/r4.0}"
    # Parse the ARXML file
    tree = ET.parse(file_path)
    root = tree.getroot()

    # List to hold ports with no connectors
    ports_with_no_connectors = []

    # Create a set of connectors by port names (to easily check if a port is connected)
    connected_ports = set()

    # Find all defined assembly connectors
    connectors = root.findall(
        ".//{}CONNECTORS/{}ASSEMBLY-SW-CONNECTOR".format(namespace, namespace)
    )
    for connector in connectors:
        source_port = connector.find(
            "{}PROVIDER-IREF/{}TARGET-P-PORT-REF".format(namespace, namespace)
        ).text.split("/")[-1]
        destination_port = connector.find(
            "{}REQUESTER-IREF/{}TARGET-R-PORT-REF".format(namespace, namespace)
        ).text.split("/")[-1]

        connected_ports.add(source_port)
        connected_ports.add(destination_port)
        # print(source_port)

    # Find all defined delegartion connectors
    connectors = root.findall(
        ".//{}CONNECTORS/{}DELEGATION-SW-CONNECTOR".format(namespace, namespace)
    )
    for connector in connectors:
        source_port = connector.find(
            "{}INNER-PORT-IREF/{}P-PORT-IN-COMPOSITION-INSTANCE-REF".format(
                namespace, namespace
            )
        )
        destination_port = connector.find(
            "{}INNER-PORT-IREF/{}R-PORT-IN-COMPOSITION-INSTANCE-REF".format(
                namespace, namespace
            )
        )

        if source_port is not None:
            source_port_name = source_port.find(
                "{}TARGET-P-PORT-REF".format(namespace)
            ).text.split("/")[-1]
            # print(source_port_name)
            connected_ports.add(source_port_name)
        else:
            destination_port_name = destination_port.find(
                "{}TARGET-R-PORT-REF".format(namespace)
            ).text.split("/")[-1]
            # print(destination_port_name)
            connected_ports.add(destination_port_name)

    for sw_component in tree.findall(
        ".//{}APPLICATION-SW-COMPONENT-TYPE".format(namespace)
    ):
        component_name = sw_component.find("{}SHORT-NAME".format(namespace)).text
        # print(component_name)
        # Find all PORTS elements within the component
        ports = sw_component.findall(".//{}PORTS/*".format(namespace))

        # Check each port, and if it is not in the connected_ports set, it's an open port with no connector
        for port in ports:
            port_name = port.find("{}SHORT-NAME".format(namespace)).text
            port_type = (
                port.tag
            )  # The tag will tell us the type of port (e.g., PPORT, RPORT)

            # If this port is not in the connected_ports set, add it to the result list
            if port_name not in connected_ports:
                # If this port is pr and interface is NV then ignore the port
                if port.tag == namespace + "PR-PORT-PROTOTYPE":
                    interface = port.find(
                        "{}PROVIDED-REQUIRED-INTERFACE-TREF".format(namespace)
                    )
                    if interface.get("DEST") == "NV-DATA-INTERFACE":
                        continue
                # If this port is required type and interface is AUTOSAR inetrface, then ignore
                if port.tag == namespace + "R-PORT-PROTOTYPE":
                    interface = port.find("{}REQUIRED-INTERFACE-TREF".format(namespace))
                    if interface.text.split("/")[1].casefold() == "AUTOSAR".casefold():
                        continue
                # If this port in the DCM application then ignore
                if component_name.casefold().startswith("DCM_Bridge".casefold()):
                    continue
                ports_with_no_connectors.append(
                    {
                        "Component": component_name,
                        "Port Name": port_name,
                        "Port Type": port_type,
                    }
                )

    # Print the found ports with no connectors
    if ports_with_no_connectors:
        print("Found Ports With No Connectors:")
        for port in ports_with_no_connectors:
            print(
                f"Component: {port['Component']}, Port Name: {port['Port Name']}, Port Type: {port['Port Type']}"
            )
    else:
        print("All ports are connected to others.")


# Example usage
arxml_file_path = "./SwCC_TMPT.arxml"  # Provide the correct path to your ARXML file
find_open_ports_in_arxml(arxml_file_path)
