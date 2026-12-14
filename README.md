# Password-strength-checker
A python based password strength checker that evaluates the level of security a password holds based on length, character variety, common password patterns and repetition of characters. it provides a strength rating as well as recommendations to help users create strong passwords. Uses secure input to ensure passwords are never displayed or stored.


## Features
 
- Password input using Python’s getpass module
- Checks for uppercase letters
- Checks for lowercase letters
- Checks for numerical digits
- Checks for special characters
- Evaluates password strength based on the criteria met
- Provides recommendations for improving password security

## Technologies Used

- Python 3
- getpass – for password input
- string – for accessing predefined character sets

## Future Improvements

- Improve password strength evaluation. My program does not detect some weak passwords that pass every rule such as the folowing alphabet run: Abcdefghijk1!
- Display password length visually. Instead of seeing a blank space as the user enters the password, I could represent each character as an asterik for instance. 

## How to Run

1. Clone this repository:
  https://github.com/donnetejemwa/Password-strength-checker.git
3. Navigate to the project directory
4. Run the Python file:
   python password_checker.py
