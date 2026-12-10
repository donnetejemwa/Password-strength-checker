import getpass 
import string

score=0
advice=[]

uppercase=any([1 if c in string.ascii_uppercase else 0 for c in password)]
lowercase=any([1 if c in string.ascii_lowercase else 0 for c in password)]
digit=any([1 if c in string.ascii_digit else 0 for c in password)]
special_char= any([q if c in string.ascii_punctuation else 0 for c in password)]

character_mix=[uppercase, lowercase, digit, special_char]
#retrieve the password discretely and repeat until its strong
def main():
 file=open("common_password.txt", "r")
  common_passwords=file.readlines().splitlines().lower()

  password= getpass.getpass("Enter Password")
  check(password, common_passwords)
  while score<6:
    password= getpass.getpass("Enter a Stronger Password")
    check(password, common_paswords)

def check(password, common_passwords):
  if password="":
   return("Empty password")
  if password.lower() in common_passwords:
   return("This password is on the list of very common passwords; attackers try these first.")
   
  












  