import re

# re.match(pattern,string):-Tries to match the pattern at the start of the string.Returns None if no match is found.

# Example:
 dig = re.match(r'\d','34python')


 #match the phone number
 #"123-456-7890"

#  pattern = r"\d{3}-\d{3}-{4}"
#  text = "my number is 1234-456-7890"
#  number = re.search(pattern, text).group()
#  print(number)   #output:123-456-7890

#------------------------------------------------------------------------------------------------------------------------------------

# match email ID

text = "Context us at support@email.com for further info"
email_pattern = r"[a-zA-z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"

email = re.search(email_pattern,text).group()
print(email)            #output=support@email.com