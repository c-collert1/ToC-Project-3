# how this works
#
#   1. main.py gives us a sorted list of tokens
#   2. The parser keeps one current token (self.token) and enumerates
#      through the list
#   3. For each grammar rule (statement, print, if, etc) there is a
#      method. That method checks the current token with expects() before
#      going to the next token. expect() destroys the token
#   4. If the tokens break a grammar rule, an error is raised and we stop parsing

class Parser:

    # Grammar:
    # START =  StatementList
    # StatementList =  { Statement }
    # Statement =  Declaration | Assign | PrintStatement | IfStatement
    # Declaration =  INTEGER ID = Expression;
    # Assign =  ID = Expression;
    # PrintStatement =  PRINT(Expression);
    # IfStatement = IF(Expression){StatementList}ElseStatement;
    # ElseStatement =  ELSE{StatementList}
    # Expression =  Operand{OP Operand}
    # Operand =  ID | NUM
    # OP =  + | - | * | / | == | != | < | > | <= | >=


    # INTEGER x = 10
    # Token = (Keyword, )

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
        return f"(Line: {self.token.line}, Pos: {self.token.col})"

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
        raise Exception(
            f'Error at {self.position()} '
            f'Read "{self.current_kind()}" but expected "{expected_kind}"'
        )

    def run(self):
        try:
            ast = self.statement_list()
            self.expect('END')
            print(f'\n{ast}\n\n{True}')
            return ast
        except BaseException as err:
            print(f'\n{err}')
            print(f'\n{False}')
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
            raise Exception(f'Error at {self.position()}')

    def declaration(self):
        # TODO: INTEGER ID = Expression;
        keyword = self.expect("INTEGER")
        Identifier = self.expect("ID")
        self.expect("=")
        exp =self.expr()
        self.expect(';')

        return{
            'node_type': 'Declaration',
            'keyword': keyword,
            'ID': Identifier,
            'Expression': exp
        }

    def assign(self):
        # TODO: ID = Expression;
        raise NotImplementedError('assign')

    def print_statement(self):
        # TODO: PRINT(Expression);
        raise NotImplementedError('print_statement')

    def if_statement(self):
        # TODO: IF(Expression) Block ElseStatement
        raise NotImplementedError('if_statement')

    def else_statement(self):
        # TODO: ELSE Block
        raise NotImplementedError('else_statement')

    def block(self):
        self.expect('{')
        statements = self.statement_list(in_block=True)
        self.expect('}')
        return statements

    def expr(self):
        # TODO: Operand { OP Operand }
        
        raise NotImplementedError('expr')

    def operand(self):
        # TODO: ID | NUM
        kind = self.current_kind()
        if kind in ('ID', 'NUM'):
            return kind
        raise NotImplementedError('operand')


def parse(tokens):
    return Parser(tokens).run()