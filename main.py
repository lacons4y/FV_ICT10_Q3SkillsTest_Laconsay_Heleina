from pyscript import document, display

def validate_account(e):
    document.getElementById('result').innerHTML = ""

    username = document.getElementById('username').value
    username_length = len(username)
    password = document.getElementById("password").value
    password_length = len(password)
    password_has_number = any(char.isdigit() for char in password)
    password_has_letter = any(char.isalpha() for char in password)

    if username_length < 7: # this ensures that the username reaches the minimum amount of characters, which is 7
        display(f'❌ Username is too short, please add {7 - username_length} more characters.', target='result')

    elif password_length < 10: # same as the previous one, but this is for the password
        display(f'❌ Password is too short, please add {10 - password_length} more character/s.', target='result')

    elif password_has_number == False:
        display(f'❌ Must have at least one number.', target='result')

    elif password_has_letter == False:
        display(f'❌ Must have at least one letter.', target='result')
    
    # makes sure the password meets the following requirements: at least one letter and one number

    else:
        display(f'✅ Account has been succesfully created! You may now proceed to sign in.', target='result')