#creating a function called "convert"
def convert(text):
    #converting :) to 🙂
    text = text.replace(":)", "🙂")
    #converting :( to 🙁
    text = text.replace(":(", "🙁")
    return text

#creating a function called "main"
def main():
    user_input = input("")
    result = convert(user_input)
    print(result)

#calling main function at the end
main()
