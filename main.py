import sys
import operator

import tokenizer as tokenizer
import parser as parser
import interpreter as interpreter
from errors import LexicalError, SCWRuntimeError

# Claude wanted the exit codes for its run_tests.py here
EXIT_OK = 0
EXIT_LEXICAL = 1
EXIT_SYNTAX = 2
EXIT_RUNTIME = 3
EXIT_FILE = 4


def run_file(file_name):
    try:
        tokens = tokenizer.tokenize_file(file_name)
    except FileNotFoundError:
        print(f"File Error: could not open '{file_name}'")
        return EXIT_FILE
    except LexicalError as err:
        print(f"{err.category}: {err}, program not executed")
        return EXIT_LEXICAL

    # Because of the way we handled the tokenization
    # we will have to order the tokens in or before the parser
    sortedTokens = sorted(tokens, key=operator.attrgetter("line", "col"))


    # print(f"{'TYPE':<15} {'VALUE':<20} {'LINE':<10} {'COLUMN':<10}")
    # for token in sortedTokens:
    #     print(f"{token.type:<15} {token.value:<20} {token.line:<10} {token.col + 1:<10}")
    # print(f"Total Tokens: {len(sortedTokens)}\n")

    tree = parser.parse(sortedTokens)
    if tree is None:
        return EXIT_SYNTAX

    try:
        interpreter.interpret(tree)
    except SCWRuntimeError as err:
        print(f"{err.category}: {err}")
        return EXIT_RUNTIME

    return EXIT_OK


if __name__ == "__main__":
    args = [a for a in sys.argv[1:]]
    if args:
        choice = args[0]
    else:
        print("Enter test file number (1-19):")
        choice = input()

    if choice.isdigit():
        file_name = "tests/test" + choice + ".scw"
    else:
        file_name = choice

    sys.exit(run_file(file_name))
