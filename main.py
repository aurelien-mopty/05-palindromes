import unicodedata
import re

def ispalindrome(p):
    """
    - prend en argument une chaine de caractères p
    
    - retourne un booléen exprimant la vérité de « p est un palindrome ». 

    >>> ispalindrome('été')
    True
    """
    p=unicodedata.normalize('NFD', p)
    p= ''.join(ch for ch in p if unicodedata.category(ch) != 'Mn')
    p= p.lower()
    p = re.sub(r'[^a-z0-9]', '', p)
    palindrome=p[::-1]
    palindrome= unicodedata.normalize('NFD', palindrome)
    palindrome= ''.join(ch for ch in palindrome if unicodedata.category(ch) != 'Mn')
    palindrome= palindrome.lower()
    palindrome = re.sub(r'[^a-z0-9]', '', palindrome)
    return palindrome == p


def main():
    for s in ["radar", "kayak", "level", "rotor", "civique", "deifie"]:
        print(s, ispalindrome(s))

if __name__ == "__main__":
    main()
