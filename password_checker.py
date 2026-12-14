import getpass 
import string
import os

def main():
 file_path = os.path.join(os.path.dirname(__file__), "common_passwords.txt")
 file=open(file_path, "r")
 common_passwords=file.read().splitlines()
 file.close()

 password= getpass.getpass("Enter Password")
 return_score=check(password, common_passwords)
 while return_score<6:
  password= getpass.getpass("Enter a Stronger Password")
  return_score=check(password, common_passwords)

def check(password, common_passwords):
   score=0
   label="WEAK"
   advice=[]
   uppercase=[1 if c in string.ascii_uppercase else 0 for c in password]
   lowercase=[1 if c in string.ascii_lowercase else 0 for c in password]
   digit=[1 if c in string.digits else 0 for c in password]
   special_char= [1 if c in string.punctuation else 0 for c in password]
   if password=="":
     print("You have entered an empty password. Your password strength is WEAK and has a score of 0 / 6")
     return score
   for i in range(len(common_passwords)):
     if password.lower() == common_passwords[i].lower():
       print("This password is on the list of very common passwords; attackers try these first.Your password strength is WEAK and has a score of 0 / 6 ")
       return score
   
   password_len=len(password)
   if password_len>11:
      score+=2
   elif 7<password_len<12:
      score+=1
      advice.append(f"Your password should be at least 12 characters long. Yours has {password_len}")
   elif password_len<7:
      advice.append(f"Your password should be at least 12 characters long. Yours has {password_len}")
   if sum(digit)>0:
        score+=1
   else:
        advice.append("Add at least 1 number")
        
   if sum(special_char)>0:
        score+=1
   else:
        advice.append("Add at least 1 special character eg '@/£/!'")
     
   if sum(uppercase)>0:
        score+=1
   else:
        advice.append("Add at least 1 uppercase letter")
        
   if sum(lowercase)>0:
        score+=1
   else:
        advice.append("Add at least 1 lowercase letter")
        
   for i in range(password_len - 2):
        if password[i]==password[i+1]==password[i+2]:
            score-=1
            advice.append("Your password has repeating characters that appear consecutively such as (aaaa, 111)")
            break
  
   if score>5:
        label="STRONG"
   elif 3<score<6:
        label="MEDIUM"
   
   print(f"Your password strength is {label} and has a score of {score} / 6")
   for tip in advice:
        print("*", tip)
            
   
   return score


if __name__ == "__main__":
    main()









  