#i added fun feedback messages based on password strength 
def word_in_file(word, filename, case_sensitive=False):
    with open (filename , "rt" , encoding="UTF-8") as file:
        for line in file:
            fileword=line.strip() 
            if case_sensitive:
                if fileword == word:
                    return True  
            else:
                if fileword.lower() == word.lower():
                    return True
    return False    
def word_has_character(word, character_list):
    for letter in word:
        if letter in character_list:
            return True
    return False

def word_complexity(word):
    LOWER = ["a", "b", "c", "d" , "e", "f",
     "g", "h", "i", "j", "k", "l" ,
     "m", "n", "o", "p", "q", "r",
     "s", "t", "u" ,"v", "w" ,"x",
     "y" ,"z"]
    UPPER = ["A", "B" ,"C" ,"D" ,"E" ,"F",
     "G" ,"H", "I" ,"J", "K", "L" ,
     "M" ,"N" ,"O", "P" ,"Q" ,"R" ,
     "S", "T", "U" ,"V" ,"X" ,
     "Y" ,"Z"]
    DIGITS = ["0", "1", "2", "3", "4" ,"5", "6", "7", "8", "9"]
    SPECIAL = ["!", "@", "#", "$", "%", "^",
     "&", "*", "(" , ")", "-" ,"_", "=", 
     "+", "[", "]", "{", "}" ,"|" ,";", ":",
     "'", " \"" ,"," ,"." ,"/", "\\", "`" ,"~"]
    
    complexity_rating = 0

    if word_has_character(word, LOWER):
        complexity_rating += 1

    if word_has_character(word,UPPER):
        complexity_rating +=1
    
    if word_has_character(word,DIGITS):
        complexity_rating += 1
    
    if word_has_character(word,SPECIAL):
        complexity_rating += 1

    return complexity_rating

def password_strength(password, min_length = 10 , strong_length = 16):
    if word_in_file(password, "wordlist.txt", False):
        print("password is a dictionary word and is not secure ")
        return 0
    
    if word_in_file(password, "toppasswords.txt", True):
        print("password is a commonly used password and is not secure")
        return 0
    
    if len(password) < min_length:
        print("password is too short and is not secure")
        return 1
    
    if len(password) > strong_length:
        print("password is long, length trumps complexity. This is a good password")
        return 5
    
    complexity = word_complexity(password)
    strength = 1 + complexity
    return strength

def main():
    password = input("Enter a password: ")
    strength = password_strength(password)
    print("password strength:" ,strength)

    if strength <= 1:
        print("Very insecure password!")
    
    else:
        print("password is strong")

if __name__ == "__main__":
    main()