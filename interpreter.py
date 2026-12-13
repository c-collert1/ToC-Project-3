from errors import SCWRuntimeError

class Interpreter:
    def __init__(self, ast):
        self.ast = ast
        self.variables = {}

    def run(self):
        for statement in self.ast:
            self.execute(statement)

    def where(self, node):
        line, col = node['position']
        return f"(Line: {line}, Pos: {col})"

    # Executes code based on the type of node it is
    def execute(self, node):
        node_type = node['node_type']

        # If the node type is a declaration, add the variable and value to the table
        if node_type == 'Declaration':
            variable_name = node['ID']['value']

            if variable_name in self.variables:
                raise SCWRuntimeError(
                    f"Error at {self.where(node['ID'])} "
                    f"variable '{variable_name}' is already declared"
                )
            
            value = self.evaluate(node['Expression'])
            self.variables[variable_name] = value

        elif node_type == 'assignment':
            variable_name = node['ID']['value']

            if variable_name not in self.variables:
                raise SCWRuntimeError(
                    f"Error at {self.where(node['ID'])} "
                    f"variable '{variable_name}' is assigned before it is declared"
                )

            self.variables[variable_name] = self.evaluate(node['expression'])

        elif node_type == 'printstatement':
            print(self.evaluate(node['expression']))

        elif node_type == 'ifstatement':
            if self.evaluate(node['expression']):
                block = node['block']
            elif node['elsestatement'] is not None:
                block = node['elsestatement']['block']
            else:
                block = []

            for statement in block:
                self.execute(statement)
        else:
            raise SCWRuntimeError(f"unkown statement")

    # Evaluates numbers variables and expressions
    def evaluate(self, node):
        if node.get('node_type') == 'expression':
            left = self.evaluate(node['left'])
            right = self.evaluate(node['right'])
            operator = node['operator']['value']

            if operator == '+':
                return left + right
            if operator == '-':
                return left - right
            if operator == '*':
                return left * right
            if operator == '/':
                if right == 0:
                    raise SCWRuntimeError(
                        f"Error at {self.where(node['operator'])} division by zero"
                    )
                quotient = abs(left) // abs(right)
                if (left < 0) != (right < 0):
                    quotient = -quotient
                return quotient

            if operator == '==':
                return left == right
            if operator == '!=':
                return left != right
            if operator == '<':
                return left < right
            if operator == '>':
                return left > right
            if operator == '<=':
                return left <= right
            if operator == '>=':
                return left >= right

        if node.get('type') == 'INTEGER':
            return int(node['value'])

        # look variable up in the symbol table
        if node.get('type') == 'IDENTIFIER':
            name = node['value']
            if name not in self.variables:
                raise SCWRuntimeError(
                    f"Error at {self.where(node)} "
                    f"variable '{name}' is used before it is declared"
                )
            return self.variables[name]

        raise SCWRuntimeError(f"Internal error: cannot evaluate node {node}")
    
        

def interpret(ast):
    return Interpreter(ast).run()
