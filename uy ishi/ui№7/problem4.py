from re import findall

def ends_with_gram(words: list[str]) -> list[str]:
	lst=[]
	for i in words:
		if findall("gram$", i.lower()):
			lst.append(i)
	return lst

words = ["Gram", "InstaGram", "hello", "prograM", "diagram", "world"]
print(ends_with_gram(words))
