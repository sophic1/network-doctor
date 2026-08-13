Objective

Build a desktop application that automatically diagnoses common network problems for non-technical users and provide 
recommended actions. 

"""Version 0"""
- diagnose why a user cannot connect to a website
- desktop GUI using tkinter
- human-readable diagnostic report

#Checks
- Internet Connectivity
- DNS resolution
- TCP connection to server
- TLS handshake
- HTTP response retrieval

#Diagnosis Flow 
- Stops the diagnosis when a critical check fails
- Return structured Result objects from each check
- Interpret technical results into readable messages

#User Interface
- Enter a website hostname
- Run diagnosis with a single button
- Display disgnostic result in the window


