import sys
import socket
from datetime import datetime

#Define our Target

if len(sys.argv) == 2:
    target = socket.gethostbyname(sys.argv[1]) #Translate hostname to IPv4
else:
    print("Invalid")
    print("Syntax : Python3 Port Scanner.py <ip>")

#Add a pretty banner
print("-"*50)
print("Scanner target "+target)
print("Time Started "+str(datetime.now()))
print("-"*50)

try:
    for port in range(1,85):
        s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        socket.setdefaulttimeout(1)
        result = s.connect_ex((target,port)) #return an error indicator
        print("Checking Ports {}".format(port))
        if result == 0:
            print("Port {} is open".format(port))
        s.close
except KeyboardInterrupt:
    print("\Exiting Program")
    sys.exit()

except socket.gaierror:
    print("Hostname could not be resolved")
    sys.exit()
except socket.error:
    print("Couldn't connet to server")
    sys.exit()