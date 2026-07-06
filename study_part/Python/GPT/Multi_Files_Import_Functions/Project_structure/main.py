from utils import greet
from database import connect
from config import DEBUG

a=input("Enter the name: ")

print(greet(a))

connect()

print(DEBUG)
