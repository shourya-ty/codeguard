import ast

source = """
def classify(x):
    if x > 0:
        return True
    return False
"""

tree = ast.parse(source)

print(ast.dump(tree, indent=4))