import nmap

scanner = nmap.PortScanner()

while True:
    targetIP = input("Enter target IP address: ")
    startPort = input("Enter start port: ")
    endPort = input("Enter end port: ")

    print(f"\nScanning {targetIP} from port {startPort} to {endPort}...\n")

    try:
        scanner.scan(targetIP, f"{startPort}-{endPort}")
    except Exception as e:
        print("Error scanning:", e)
        continue

    hosts = scanner.all_hosts()
    if not hosts:
        print("Unable to detect IP.")
    else:
        for host in hosts:
            print("Host :", host, "(", scanner[host].hostname(), ")")
            print("State :", scanner[host].state())
                
            for protocol in scanner[host].all_protocols():
                print("\nProtocol :", protocol)
                ports = scanner[host][protocol].keys()    
                
                for port in ports:
                    state = scanner[host][protocol][port]['state']
                    name = scanner[host][protocol][port]['name']
                    print("Port :", port, "\tState :", state, "\tService :", name)
                
    scanAgain = input("\nDo you want to run another scan? (yes/no): ").strip().lower()
    
    if scanAgain != "yes":
        print("Exiting port scanner.")
        break
