# Mini-SCW test results

**19/19 passed.** Exit codes: 0 ok, 1 lexical, 2 syntax, 3 semantic/runtime.

## Test 1: Basic execution: declarations, assignment, PRINT, comments, multiple statements

- Input file: `tests\test1.scw`
- Result: **PASS**
- Predicted: exit 0 (ok)
- Actual: exit 0 (ok)

Predicted output:
```
5
10
15
42
```
Actual output:
```
5
10
15
42
```

## Test 2: Spec Example A: precedence with parentheses (expected 13)

- Input file: `tests\test2.scw`
- Result: **PASS**
- Predicted: exit 0 (ok)
- Actual: exit 0 (ok)

Predicted output:
```
13
```
Actual output:
```
13
```

## Test 3: Spec Example B: IF condition true takes the IF block (expected 6)

- Input file: `tests\test3.scw`
- Result: **PASS**
- Predicted: exit 0 (ok)
- Actual: exit 0 (ok)

Predicted output:
```
6
```
Actual output:
```
6
```

## Test 4: Arithmetic: precedence, left associativity, nested parentheses

- Input file: `tests\test4.scw`
- Result: **PASS**
- Predicted: exit 0 (ok)
- Actual: exit 0 (ok)

Predicted output:
```
14
3
2
20
20
38
```
Actual output:
```
14
3
2
20
20
38
```

## Test 5: Arithmetic: negative results and division truncating toward zero

- Input file: `tests\test5.scw`
- Result: **PASS**
- Predicted: exit 0 (ok)
- Actual: exit 0 (ok)

Predicted output:
```
-7
3
-3
-3
3
0
-12
```
Actual output:
```
-7
3
-3
-3
3
0
-12
```

## Test 6: Control flow: IF true, ELSE (false), and all six comparison operators

- Input file: `tests\test6.scw`
- Result: **PASS**
- Predicted: exit 0 (ok)
- Actual: exit 0 (ok)

Predicted output:
```
1
0
1
1
0
1
0
```
Actual output:
```
1
0
1
1
0
1
0
```

## Test 7: Control flow: nested IF, assignment inside blocks, global scope after a block

- Input file: `tests\test7.scw`
- Result: **PASS**
- Predicted: exit 0 (ok)
- Actual: exit 0 (ok)

Predicted output:
```
11
10
```
Actual output:
```
11
10
```

## Test 8: Lexical failure: unknown character '@'

- Input file: `tests\test8.scw`
- Result: **PASS**
- Predicted: exit 1 (lexical)
- Actual: exit 1 (lexical)

Predicted output:
```
Lexical Error (Line 4): invalid character '@'
Lexical Error: 1 lexical error(s) found, program not executed
```
Actual output:
```
Lexical Error (Line 4): invalid character '@'
Lexical Error: 1 lexical error(s) found, program not executed
```

## Test 9: Lexical failure: malformed numbers (3.5 and 12abc), all errors reported

- Input file: `tests\test9.scw`
- Result: **PASS**
- Predicted: exit 1 (lexical)
- Actual: exit 1 (lexical)

Predicted output:
```
Lexical Error (Line 3): illegal number format '3.5'
Lexical Error (Line 4): illegal number format '12abc'
Lexical Error: 2 lexical error(s) found, program not executed
```
Actual output:
```
Lexical Error (Line 3): illegal number format '3.5'
Lexical Error (Line 4): illegal number format '12abc'
Lexical Error: 2 lexical error(s) found, program not executed
```

## Test 10: Syntax failure: missing semicolon

- Input file: `tests\test10.scw`
- Result: **PASS**
- Predicted: exit 2 (syntax)
- Actual: exit 2 (syntax)

Predicted output:
```
Syntax Error: Error at (Line: 4, Pos: 1) Read "PRINT" but expected ";"
```
Actual output:
```
Syntax Error: Error at (Line: 4, Pos: 1) Read "PRINT" but expected ";"
```

## Test 11: Syntax failure: unmatched parenthesis

- Input file: `tests\test11.scw`
- Result: **PASS**
- Predicted: exit 2 (syntax)
- Actual: exit 2 (syntax)

Predicted output:
```
Syntax Error: Error at (Line: 3, Pos: 13) Read ";" but expected ")"
```
Actual output:
```
Syntax Error: Error at (Line: 3, Pos: 13) Read ";" but expected ")"
```

## Test 12: Syntax failure: unmatched brace (missing closing })

- Input file: `tests\test12.scw`
- Result: **PASS**
- Predicted: exit 2 (syntax)
- Actual: exit 2 (syntax)

Predicted output:
```
Syntax Error: Error at (Line: 8, Pos: 1) Read "END" but expected "}"
```
Actual output:
```
Syntax Error: Error at (Line: 8, Pos: 1) Read "END" but expected "}"
```

## Test 13: Runtime failure: reading an undeclared variable (earlier output still appears)

- Input file: `tests\test13.scw`
- Result: **PASS**
- Predicted: exit 3 (runtime)
- Actual: exit 3 (runtime)

Predicted output:
```
1
Semantic/Runtime Error: Error at (Line: 5, Pos: 7) variable 'y' is used before it is declared
```
Actual output:
```
1
Semantic/Runtime Error: Error at (Line: 5, Pos: 7) variable 'y' is used before it is declared
```

## Test 14: Runtime failure: redeclaring an existing variable

- Input file: `tests\test14.scw`
- Result: **PASS**
- Predicted: exit 3 (runtime)
- Actual: exit 3 (runtime)

Predicted output:
```
Semantic/Runtime Error: Error at (Line: 4, Pos: 9) variable 'x' is already declared
```
Actual output:
```
Semantic/Runtime Error: Error at (Line: 4, Pos: 9) variable 'x' is already declared
```

## Test 15: Runtime failure: assigning to a variable that was never declared

- Input file: `tests\test15.scw`
- Result: **PASS**
- Predicted: exit 3 (runtime)
- Actual: exit 3 (runtime)

Predicted output:
```
Semantic/Runtime Error: Error at (Line: 4, Pos: 1) variable 'y' is assigned before it is declared
```
Actual output:
```
Semantic/Runtime Error: Error at (Line: 4, Pos: 1) variable 'y' is assigned before it is declared
```

## Test 16: Runtime failure: division by zero (first division is fine)

- Input file: `tests\test16.scw`
- Result: **PASS**
- Predicted: exit 3 (runtime)
- Actual: exit 3 (runtime)

Predicted output:
```
5
Semantic/Runtime Error: Error at (Line: 5, Pos: 10) division by zero
```
Actual output:
```
5
Semantic/Runtime Error: Error at (Line: 5, Pos: 10) division by zero
```

## Test 17: Boundary: program with zero statements (only comments, incl. commented-out bad code)

- Input file: `tests\test17.scw`
- Result: **PASS**
- Predicted: exit 0 (ok)
- Actual: exit 0 (ok)

Predicted output:
```

```
Actual output:
```

```

## Test 18: Boundary: implementation limit - Python ints are unbounded, so no overflow

- Input file: `tests\test18.scw`
- Result: **PASS**
- Predicted: exit 0 (ok)
- Actual: exit 0 (ok)

Predicted output:
```
10000000000000000000000
100000000001
```
Actual output:
```
10000000000000000000000
100000000001
```

## Test 19: IF without ELSE (ELSE optional): true runs the block, false skips it and execution continues

- Input file: `tests\test19.scw`
- Result: **PASS**
- Predicted: exit 0 (ok)
- Actual: exit 0 (ok)

Predicted output:
```
1
3
4
```
Actual output:
```
1
3
4
```

