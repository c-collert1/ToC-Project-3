import re
from lexerToken import Token
from errors import LexicalError

KEYWORDS = ["INTEGER", "PRINT", "IF", "ELSE"]
OPERATORS = [">=", "<=", "==", "!=", ">", "<", "+", "-", "*", "/", "="]
SYMBOLS = ["(", ")", "{", "}", ";"]

def remove_comments(input):
    return re.sub(r"//.*", "", input)


def tokenize_keywords(input, line_num):
    tokens = []
    tokenPattern = re.compile(r"\b(?:" + "|".join(KEYWORDS) + r")\b")

    for match in tokenPattern.finditer(input):
        tokens.append(
            Token("KEYWORD", match.group(), line_num, match.start())
        )

    return tokens


def tokenize_identifiers(input, line_num):
    tokens = []
    tokenPattern = re.compile(r"\b[a-zA-Z][a-zA-Z0-9_]*\b")

    for match in tokenPattern.finditer(input):
        t = match.group()
        # skip keywords
        if t in KEYWORDS:
            continue
        tokens.append(
            Token("IDENTIFIER", t, line_num, match.start())
        )

    return tokens


def tokenize_numbers(input, line_num):
    tokens = []
    intPattern = re.compile(r"(?<![\w.])[0-9]+(?![\w.])")

    for match in intPattern.finditer(input):
        tokens.append(
            Token("INTEGER", match.group(), line_num, match.start())
        )

    return tokens


def tokenize_operators(input, line_num):
    tokens = []
    search = "|".join(re.escape(i) for i in OPERATORS)
    tokenPattern = re.compile(search)

    for match in tokenPattern.finditer(input):
        tokens.append(
            Token("OPERATOR", match.group(), line_num, match.start())
        )

    return tokens


def tokenize_symbols(input, line_num):
    tokens = []
    search = "|".join(re.escape(i) for i in SYMBOLS)
    tokenPattern = re.compile(search)

    for match in tokenPattern.finditer(input):
        tokens.append(
            Token("SYMBOL", match.group(), line_num, match.start())
        )

    return tokens

# takes the full code, removes everything we found in the grammar, 
# then classifies everything left over as some error
def find_errors(code, line_tokens, line_num):
    
    error_count = 0
    chars = list(code)

    for token in line_tokens:
        start = token.col
        for i in range(start, start + len(token.value)):
            chars[i] = " "

    leftover = "".join(chars)

    # COMMENTED CAUSE IDK IF WE NEED AND MADE OUTPUT A LOT TO READ
    #print("----- leftover -----")
    #print(leftover.split());
    #print("----- end of leftover -----")

    for bad in leftover.split():
        if re.fullmatch(r"\d[\w.]*|\.\d+", bad):
            print(f"Lexical Error (Line {line_num}): illegal number format '{bad}'")
        elif re.fullmatch(r"\w+", bad):
            print(f"Lexical Error (Line {line_num}): illegal identifier '{bad}'")
        else:
            print(f"Lexical Error (Line {line_num}): invalid character '{bad}'")
        error_count += 1

    return error_count


def tokenize_file(file_path):
    tokens = []
    line_num = 1
    total_errors = 0

    with open(file_path, "r") as file:
        for line in file:
            code = remove_comments(line)

            line_tokens = []
            line_tokens.extend(tokenize_keywords(code, line_num))
            line_tokens.extend(tokenize_identifiers(code, line_num))
            line_tokens.extend(tokenize_operators(code, line_num))
            line_tokens.extend(tokenize_numbers(code, line_num))
            line_tokens.extend(tokenize_symbols(code, line_num))

            total_errors += find_errors(code, line_tokens, line_num)
            tokens.extend(line_tokens)

            line_num += 1

    if total_errors > 0:
        raise LexicalError(f"{total_errors} lexical error(s) found")

    tokens.append(Token("END", "", line_num, 0))
    return tokens