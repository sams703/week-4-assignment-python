file = open('newFile.pdf', 'w')
file.write("hello world, this is amazing\n")

# Reading a file
file = open('newFile.pdf', 'r')
data = file.read()
print(data) 

# append a content to a file
file = open('newFile.pdf', 'a')
file.write("invite faith to the party\n")
file.write(" Hello mummy i miss you")


# error handling with try-except
try:
    file = open('newFile.pdf', 'r')
    content= file.read()
    print (content)
except FileNotFoundError: 
    print("File not found")
# finally block to ensure file closure
finally:
    file.close()
    print("File closed successfully")