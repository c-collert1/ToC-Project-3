class Interpreter:
    def __init__(self, ast):
        self.ast = ast
        self.variables = {}

    def run(self):
        for statement in self.ast:
            self.execute(statement)

        # FOR DEBUGGING: PRINTS VARIBLE TABLE
        print("Variables:", self.variables)

    # Executes code based on the type of node it is
    def execute(self, node):
        node_type = node['node_type']

        # If the node type is a declaration, add the variable and value to the table
        if node_type == 'Declaration':
            variable_name = node['ID']['value']
            value = self.evaluate(node['Expression'])

            self.variables[variable_name] = value
        elif node_type == 'assignment':
            pass
        elif node_type == 'printstatement':
            pass
        elif node_type == 'ifstatement':
            pass

    # Evaluates numbers variables and expressions
    def evaluate(self, node):
        # Evaluates the integer to a python integer
        # needs .get('type') because not all nodes have a 'type' field some have 'node_type'
        if node.get('type') == 'INTEGER':
            return int(node['value'])
        

def interpret(ast):
    return Interpreter(ast).run()
