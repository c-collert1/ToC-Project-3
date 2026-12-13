from pprint import pprint
from errors import SCWSyntaxError

class Parser:

    # Grammar:
    # START          =  StatementList
    # StatementList  =  { Statement }
    # Statement      =  Declaration | Assign | PrintStatement | IfStatement
    # Declaration    =  INTEGER ID = Expression ;
    # Assign         =  ID = Expression ;
    # PrintStatement =  PRINT Expression ;
    # IfStatement    =  IF ( Condition ) Block ElseStatement
    # ElseStatement  =  ELSE Block | ' '
    # Block          =  { StatementList }
    # Condition      =  Expression REL Expression
    # Expression     =  Term { ADD Term }
    # Term           =  Operand { MUL Operand }
    # Operand        =  ID | NUM | ( Expression )
    # ADD = + | -
    # MUL = * | /
    # REL = == | != | < | > | <= | >=
    

    def __init__(self, tokens):
        self.tokens = tokens
        self.index = 0
        self.token = self.tokens[0]

    def advance(self):
        if self.index < len(self.tokens) - 1:
            self.index += 1
        self.token = self.tokens[self.index]

    def current_kind(self):
        if self.token.type == "IDENTIFIER":
            return "ID"
        if self.token.type == "INTEGER":
            return "NUM"
        if self.token.type == "END":
            return "END"
        return self.token.value

    def position(self):
        return f"(Line: {self.token.line}, Pos: {self.token.col + 1})"

    def make_node(self, token):
        return {
            'type': token.type,
            'position': (token.line, token.col + 1),
            'value': token.value
        }

    def expect(self, expected_kind):
        if self.current_kind() == expected_kind:
            node = self.make_node(self.token)
            self.advance()
            return node
        raise SCWSyntaxError(
            f'Error at {self.position()} '
            f'Read "{self.current_kind()}" but expected "{expected_kind}"'
        )

    def run(self):
        try:
            ast = self.statement_list()
            self.expect('END')

            # print(f'\n{ast}\n\n{True}')
            # print("\nAST:")
            # pprint(ast, indent=4, sort_dicts=False)

            return ast
        except SCWSyntaxError as err:
            print(f'{err.category}: {err}')
            return None


    # the reason i have the in_block flag is because i reuse
    # the statement_list for if else statements too.
    # i just implemented the block already showing how it would work
    def statement_list(self, in_block=False):
        statements = []
        while self.current_kind() != 'END':
            if in_block and self.current_kind() == '}':
                break
            statements.append(self.statement())
        return statements

    def statement(self):
        kind = self.current_kind()
        if kind == 'INTEGER':
            return self.declaration()
        elif kind == 'ID':
            return self.assign()
        elif kind == 'PRINT':
            return self.print_statement()
        elif kind == 'IF':
            return self.if_statement()
        else:
            raise SCWSyntaxError(
                f'Error at {self.position()} '
                f'Read "{kind}" but expected a statement'
            )

    def declaration(self):
        keyword = self.expect("INTEGER")
        Identifier = self.expect("ID")
        self.expect("=")
        exp = self.expr()
        self.expect(';')

        return{
            'node_type': 'Declaration',
            'keyword': keyword,
            'ID': Identifier,
            'Expression': exp
        }

    def assign(self):
        identifier = self.expect("ID")
        self.expect("=")
        expr = self.expr()
        self.expect(';')

        return{
            'node_type': 'assignment',
            'ID': identifier,
            'expression': expr
        }


    def print_statement(self):
        self.expect("PRINT")
        expr = self.expr()
        self.expect(";")

        return{
            'node_type': 'printstatement',
            'expression': expr
        }

    def if_statement(self):
        self.expect("IF")
        self.expect("(")
        expr = self.condition()
        self.expect(")")
        block = self.block()

        # ElseStatement is either an else block or epsilon
        elsestatement = None
        if self.current_kind() == 'ELSE':
            elsestatement = self.else_statement()
        
        return{
            'node_type': 'ifstatement',
            'expression': expr,
            'block': block,
            'elsestatement': elsestatement
        }


    def else_statement(self):
        self.expect("ELSE")
        block = self.block()

        return{
            'node_type': 'elsestatement',
            'block': block
        }

    def block(self):
        self.expect('{')
        statements = self.statement_list(in_block=True)
        self.expect('}')
        return statements

    ADD_OPS = { '+', '-' }
    MUL_OPS = { '*', '/' }
    REL_OPS = { '==', '!=', '<', '>', '<=', '>=' }
    OPERATORS = ADD_OPS | MUL_OPS | REL_OPS

    def expr(self):
        left = self.term()

        # Keeps repeating in case there are more OP and Terms
        while self.current_kind() in self.ADD_OPS:
            operator = self.op(self.ADD_OPS)
            right = self.term()

            left = {
                'node_type': 'expression',
                'left': left,
                'operator': operator,
                'right': right
            }

        return left

    def condition(self):
        left = self.expr()
        operator = self.op(self.REL_OPS)
        right = self.expr()

        return {
            'node_type': 'expression',
            'left': left,
            'operator': operator,
            'right': right
        }

    def term(self):
        left = self.operand()

        while self.current_kind() in self.MUL_OPS:
            operator = self.op(self.MUL_OPS)
            right = self.operand()

            left = {
                'node_type': 'expression',
                'left': left,
                'operator': operator,
                'right': right
            }

        return left

    def operand(self):
        kind = self.current_kind()
        if kind in ('ID', 'NUM'):
            return self.expect(kind)

        if kind == '(':
            self.expect('(')
            expr = self.expr()
            self.expect(')')
            return expr

        raise SCWSyntaxError(
            f'Error at {self.position()} '
            f'Read "{kind}" but expected an operand (variable, number, or "(")'
        )

    def op(self, allowed):
        kind = self.current_kind()

        if kind in allowed:
            return self.expect(kind)

        raise SCWSyntaxError(
            f'Error at {self.position()} '
            f'Read "{kind}" but expected one of {sorted(allowed)}'
        )


def parse(tokens):
    return Parser(tokens).run()