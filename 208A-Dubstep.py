remix = input()
original_words = remix.split('WUB')       # WUB diye vag kore list banai
filtered_words = [word for word in original_words if word != '']  # khali word bad
print(' '.join(filtered_words))           # space diye jora lagai
