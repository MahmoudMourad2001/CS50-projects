def convert(text):
    return text.replace(":)", "🙂").replace(":(", "🙁")

def main():
    face = input(" give word and eme : ")
    new = convert(face)
    print (new)

main()
