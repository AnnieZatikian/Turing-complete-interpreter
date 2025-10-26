# Mini Language Interpreter (Python)

This project is a **Turing-complete interpreter** built in Python as part of a programming language implementation assignment. It supports:

- Arithmetic operations
- Boolean logic
- Parentheses and precedence
- Execution from source files or interactive mode

---



###  Stage 1: Basic Calculator
- Supports real numbers
- Handles:
  - Parentheses
  - Unary negation
  - Binary operators: `+`, `-`, `*`, `/`

###  Stage 2: Boolean Logic
- Comparisons: `==`, `!=`, `<`, `>`, `<=`, `>=`
- Boolean literals: `true`, `false`
- Logical operators: `and`, `or`, `!`
- Mixed arithmetic + logical expressions

---
### Stage 3: Text Values
- String literals: `"hello world"`
- Binary concatenation: `"hello" + " world"`
- Equality & inequality between strings: `"a" == "a"`, `"a" != "b"`
- Type coercion in mixed expressions: `"abc" + 5` becomes `"abc5.0"`

### Stage 4: Global Variables & Print
- Global variable assignment using `=`, e.g. `x = 10`
- Variables can be reused and mutated:
  ```plaintext
  quickMaths = 10
  quickMaths = quickMaths + 2

### Stage 5: Control Flow & Statements
In this stage, we expand the language to support full program flow control and statement execution.

#### 🔹 New Features:

- **Control Flow:**
  - `if (condition) { ... }`
  - `if-else` statements
  - `while (condition) { ... }` loops

- **Blocks:**
  - Group multiple statements using `{ ... }`

- **Input Expression:**
  - `input("Prompt")` for reading user input

- **Assignment:**
  - Variables can be assigned and updated using `=`

#### 🧪 Example:

```ppl
x = 5
y = input("Enter a number: ")

if (x < y) {
  print "x is less"
} else {
  print "x is not less"
}

counter = 0
while (counter < 3) {
  print counter
  counter = counter + 1
}
```

#### 🛠 Notes:
- Expressions that are not part of `print` or an assignment won't produce output.
- The parser now supports full statement parsing and nested logic.

---
### Stage 6: List Data Structure
- **List literal syntax:** `[1, 2, 3]`
- **Access elements:** `myList[0]`
- **Push new items:** `myList.push(4)`
- **Remove by index:** `myList.remove(1)`

#### 🧪 Example:
```ppl
myList = [10, 20, 30]
print myList[1]  # 20
myList.push(40)
print myList[3]  # 40
myList.remove(0)
print myList[0]  # 20
```

Lists are stored as native Python lists internally, and all operations are bounds-checked for safety.
