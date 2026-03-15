import os

password = "12345"

def insecure_function():
    os.system("ls")

insecure_function()