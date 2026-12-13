import tokenizer as tokenizer
import parser as parser
import interpreter as interpreter

# def print_Tokens(tokens)

print("Enter test file number (1-5):")
test_file_num = input()

file_name = "tests/test" + test_file_num + ".scw"

# Because of the way we handled the tokenization
# we will have to order the tokens in or before the parser
tokens = tokenizer.tokenize_file(file_name)

import operator
sortedTokens = sorted(tokens, key=operator.attrgetter("line", "col"))
# print_Tokens(sortedTokens)

# print("==========================================================================================================================")

# print(f"{'TYPE':<15} {'VALUE':<20} {'LINE':<10} {'COLUMN':<10}")
# print("==========================================================================================================================")


# for token in tokens:
#     print(
#         f"{token.type:<15} "
#         f"{token.value:<20} "
#         f"{token.line:<10} "
#         f"{token.col + 1:<10} "
#     )
# print("==========================================================================================================================")
# print(f"Total Tokens: {len(tokens)}\n")


tree = parser.parse(sortedTokens);

interpreter.interpret(tree)

#for token in sortedTokens:
#    print(token.type, token.value, "Line:", token.line, "Col:", token.col)

    