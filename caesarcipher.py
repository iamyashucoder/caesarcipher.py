from art import logo
print(logo)
def encrypt(direction, text, shift):
  if direction == "encode":
    cypher_text = ""
    for letters in text:
        original_index = alphabet.index(letters)
        new_index = original_index + shift
        if new_index > 25 :
            yk = new_index % 26

            cypher_text += alphabet[yk]
        else:
            cypher_text += alphabet[new_index]
  if direction == "decode" :
    cypher_text = ""
    for letters in text:
         original_index = alphabet.index(letters)
         new_index = original_index - shift
         if shift > 25:
            new_index = new_index % 26
            cypher_text += alphabet[new_index]

            
         else:
            cypher_text += alphabet[new_index]

  print(f"your {direction} is: {cypher_text}")


run_again = True
while run_again:
   
   alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z",]
   direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:")
   text = input("Type your message:").lower()
   shift = int(input("Type the shift number:"))
   encrypt(direction, text, shift)
   again = input("do you want to run it again? type yes or no.").lower()
   if again == "no":
     run_again = False
     print("goodbye")

