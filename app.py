import socket
import threading
from datetime import datetime
import os

target = input("Enter target (IP or domain):")
target_ip = socket.gethostbyname(target)

print("-" * 50)
print("Scanning target:", target)
print("IP:", target_ip)
print("Time started:", datetime.now())
print("-" * 50)


start_port = int(input("Start port: "))
end_port = int(input("End port: "))

current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, "scan_results.txt")
file = open(file_path, "w")

file.write("Port Scan Results\n")
file.write(f"Target: {target}\n")
file.write(f"IP: {target_ip}\n")
file.write(f"Time: {datetime.now()}\n")
file.write("-" * 50 + "\n")





def scan_port(port):
    try:
        soc = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # soc.setsockopt(level, option, vlaue)
        soc.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        soc.settimeout(2)
        
        result = soc.connect_ex((target_ip, port))
        
        if result == 0 :
            try:
              service = socket.getservbyport(port)
            except:
                service = "Unknown"
                
            message = f"Port {port} OPEN - Service: {service}"
            print(message)
            file.write(message + "\n")
            
        else:
            pass
        
        soc.close()
    except:
        pass
    
    


threads = []

for port in range(start_port, end_port + 1):
    thread = threading.Thread(target=scan_port, args=(port,))
    threads.append(thread)
    
    thread.start()
    
    
for thread in threads :
    thread.join()

file.write("-" * 50 + "\n")
file.write("Scanning Finished\n")
file.close()


print("Scanning finished.")
print("Results saved in scan_results.txt")