import getpass 
import string

score=0
advice=[]

uppercase=any([1 if c in string.ascii_uppercase else 0 for c in password)]
lowercase=any([1 if c in string.ascii_lowercase else 0 for c in password)]
digit=any([1 if c in string.ascii_digit else 0 for c in password)]
special_char= any([q if c in string.ascii_punctuation else 0 for c in password)]

character_mix=[uppercase, lowercase, digit, special_char]
#retrieve the password discretely
password= getpass.getpass("Enter Password")



