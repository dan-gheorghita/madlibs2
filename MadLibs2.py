#Prompt and replace

import pyinputplus as pyip

#Words to swap from a file
key_words = ['ADJECTIVE', 'NOUN', 'ADVERB', 'VERB']

#Open file in read and read
blueprint_file = open('blueprint.txt')

blueprint_content = blueprint_file.read()

#Index for the start of an word in the string
word_lindex = 0

for index in range(len(blueprint_content)):
    #Remember last index of the word
    if blueprint_content[index] not in '!?. \n\t':
        word_rindex = index
    else:
        #Create word
        word = blueprint_content[word_lindex:word_rindex+1]
        
        if word in key_words:
            #See whether to put an or a
            if word in ['ADJECTIVE', 'ADVERB']:
                prompt_str = 'Enter an ' + word.lower() + ':\n'
            else:
                prompt_str = 'Enter a ' + word.lower() + ':\n'
            #Ask user for a substitution
            response = pyip.inputStr(prompt = prompt_str)
            blueprint_content = blueprint_content.replace(word, response, 1)
        word_lindex = index + 1

print(blueprint_content)

#Write the new string in a file
generated_text = open('generated.txt', 'w')

generated_text.write(blueprint_content)

generated_text.close()

blueprint_file.close()
