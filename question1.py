def transform_text(value):
	result = []

	for character in value:
		if character.isdigit():
			result.append("*")
		elif character.isalnum():
			result.append(character)
		else:
			result.append("1")

	return "".join(result)


entry = input("Enter a string: ")
print(transform_text(entry))

# _____________________________________________________________________________________

# def transform_text(value):
#     result = []

#     for character in value:
#         if "0" <= character <= "9":
#             result.append("*")
#         elif ("a" <= character <= "z") or ("A" <= character <= "Z"):
#             result.append(character)
#         else:
#             result.append("1")

#     return "".join(result)


# entry = input("Enter a string: ")
# print(transform_text(entry))