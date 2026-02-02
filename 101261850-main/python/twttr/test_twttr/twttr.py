def shorten(text):
    vowels = "aeiouAEIOU"
    result = ""
    for char in text:
        if char not in vowels:
            result += char
    return result

def main():
    text = input("Input: ")
    no_vowels = shorten(text)
    print("Output:", no_vowels)
if __name__== "__main__":
    main()
