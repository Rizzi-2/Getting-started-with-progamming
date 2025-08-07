print('Hello I am a Sentence')
print("Hello I am a Sentence")
text = "Hello I am a Sentence"
print(f'I am formatted sentence and I can print anything => {text}')


print(21)
Japan = 11
print(Japan)
nick_name = 'Rizzi'
print("Hello I am", nick_name, 'and I am', Japan, "years old", sep = "=>")
print()
print(f'Hello I am {nick_name} and I am {str(Japan)} years old', end= '***')

wish_message = input("Wish me Something:")
print(f'You wished me {wish_message}')

import keyword
print(f'Printing all the keywords= {keyword.kwlist} \n and the total number of keywords in python is= {len(keyword.kwlist)}')