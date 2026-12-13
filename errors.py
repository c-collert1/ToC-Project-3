class SCWError(Exception):
    category = "Error"


class LexicalError(SCWError):
    category = "Lexical Error"


class SCWSyntaxError(SCWError):
    category = "Syntax Error"


class SCWRuntimeError(SCWError):
    category = "Semantic/Runtime Error"
