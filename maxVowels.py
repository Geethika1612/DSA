'''Write a code to find the string with maximum vowels in it 
where both uppercase and lowercase vowels are considered as vowels.
input: ["Hello",Worls","Python","Programming"]
output: ["programming"]'''
'''
words= ["Hello","World","Python","Programming"]
vowel="AEIOUaeiou"
max_count=0
max_word=""
for word in words:
    count=0
    for ch in word:
        if ch in vowel:
            count+=1
        if count>max_count:
            max_count=count
            max_word=word
print(max_word)
'''

#using list comprehension

def vowels_count(word):
    return sum(1 for ch in word if ch in vowel)
words= ["Hello","World","Python","Programming"]
vowel="AEIOUaeiou"
result=max(words, key=vowels_count)
print(result)


