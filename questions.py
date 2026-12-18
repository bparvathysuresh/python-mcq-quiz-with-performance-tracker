"""
Question bank: 100 Python MCQs
Topics: Basics, Operators, Conditionals, Loops, Lists, Tuples, Sets,
        Dictionaries, Variables & Data Types, String Functions
Difficulty: easy, medium, hard (41/31/28 split)
"""

QUESTIONS = [
    # ---------------- PYTHON BASICS (10) ----------------
    {"question": "Which symbol starts a comment in Python?", "options": ["A) //", "B) #", "C) --", "D) /*"], "answer": "B", "topic": "Basics", "difficulty": "easy"},
    {"question": "What does print() do?", "options": ["A) Reads input", "B) Displays output", "C) Deletes a variable", "D) Defines a function"], "answer": "B", "topic": "Basics", "difficulty": "easy"},
    {"question": "How is a code block defined in Python?", "options": ["A) Curly braces", "B) Parentheses", "C) Indentation", "D) Semicolons"], "answer": "C", "topic": "Basics", "difficulty": "easy"},
    {"question": "Which of these is a valid variable name?", "options": ["A) 2value", "B) value_2", "C) value-2", "D) value 2"], "answer": "B", "topic": "Basics", "difficulty": "easy"},
    {"question": "What is the file extension for Python files?", "options": ["A) .pt", "B) .python", "C) .py", "D) .pyt"], "answer": "C", "topic": "Basics", "difficulty": "easy"},
    {"question": "Which keyword is used to import a module?", "options": ["A) include", "B) import", "C) using", "D) require"], "answer": "B", "topic": "Basics", "difficulty": "medium"},
    {"question": "What does input() return by default?", "options": ["A) int", "B) float", "C) str", "D) bool"], "answer": "C", "topic": "Basics", "difficulty": "medium"},
    {"question": "Which function returns the type of a variable?", "options": ["A) type()", "B) typeof()", "C) kind()", "D) class()"], "answer": "A", "topic": "Basics", "difficulty": "medium"},
    {"question": "What is the output of: print(3, 4, sep='-')", "options": ["A) 3 4", "B) 3-4", "C) 34", "D) Error"], "answer": "B", "topic": "Basics", "difficulty": "hard"},
    {"question": "What does the __name__ == '__main__' check do?", "options": ["A) Checks Python version", "B) Checks if file is run directly", "C) Checks for errors", "D) Checks memory usage"], "answer": "B", "topic": "Basics", "difficulty": "hard"},

    # ---------------- OPERATORS (10) ----------------
    {"question": "What is the result of 7 // 2?", "options": ["A) 3.5", "B) 3", "C) 4", "D) 1"], "answer": "B", "topic": "Operators", "difficulty": "easy"},
    {"question": "What does 10 % 3 return?", "options": ["A) 3", "B) 0", "C) 1", "D) 3.33"], "answer": "C", "topic": "Operators", "difficulty": "easy"},
    {"question": "Which operator checks equality?", "options": ["A) =", "B) ==", "C) ===", "D) eq"], "answer": "B", "topic": "Operators", "difficulty": "easy"},
    {"question": "What is 2 ** 3?", "options": ["A) 6", "B) 8", "C) 9", "D) 5"], "answer": "B", "topic": "Operators", "difficulty": "easy"},
    {"question": "Which operator is used for logical AND?", "options": ["A) &&", "B) and", "C) &", "D) AND"], "answer": "B", "topic": "Operators", "difficulty": "medium"},
    {"question": "What does 'not True' evaluate to?", "options": ["A) True", "B) False", "C) None", "D) Error"], "answer": "B", "topic": "Operators", "difficulty": "medium"},
    {"question": "What is the result of 5 != 5?", "options": ["A) True", "B) False", "C) 0", "D) Error"], "answer": "B", "topic": "Operators", "difficulty": "medium"},
    {"question": "What does x += 1 do?", "options": ["A) Sets x to 1", "B) Adds 1 to x and reassigns", "C) Compares x to 1", "D) Error"], "answer": "B", "topic": "Operators", "difficulty": "medium"},
    {"question": "What is the output of: True + True", "options": ["A) True", "B) 2", "C) Error", "D) False"], "answer": "B", "topic": "Operators", "difficulty": "hard"},
    {"question": "What does 'is' compare in Python?", "options": ["A) Values only", "B) Object identity", "C) Data types only", "D) Nothing, it's invalid"], "answer": "B", "topic": "Operators", "difficulty": "hard"},

    # ---------------- CONDITIONALS (10) ----------------
    {"question": "Which keyword starts a conditional statement?", "options": ["A) when", "B) if", "C) check", "D) cond"], "answer": "B", "topic": "Conditionals", "difficulty": "easy"},
    {"question": "Which keyword is used for 'otherwise'?", "options": ["A) else", "B) other", "C) elseif", "D) default"], "answer": "A", "topic": "Conditionals", "difficulty": "easy"},
    {"question": "What keyword checks another condition after if?", "options": ["A) elseif", "B) elif", "C) then", "D) or_if"], "answer": "B", "topic": "Conditionals", "difficulty": "easy"},
    {"question": "What does this print? x = 5\\nif x > 3:\\n    print('yes')", "options": ["A) yes", "B) no", "C) Error", "D) Nothing"], "answer": "A", "topic": "Conditionals", "difficulty": "easy"},
    {"question": "Can 'if' statements be nested inside each other?", "options": ["A) Yes", "B) No", "C) Only twice", "D) Only with elif"], "answer": "A", "topic": "Conditionals", "difficulty": "medium"},
    {"question": "What is the output? x = 0\\nif x:\\n    print('A')\\nelse:\\n    print('B')", "options": ["A) A", "B) B", "C) Error", "D) 0"], "answer": "B", "topic": "Conditionals", "difficulty": "medium"},
    {"question": "Which value is considered False in an if condition?", "options": ["A) 1", "B) 'hello'", "C) []", "D) [0]"], "answer": "C", "topic": "Conditionals", "difficulty": "medium"},
    {"question": "What does a ternary expression look like in Python?", "options": ["A) x if cond else y", "B) if cond then x else y", "C) cond ? x : y", "D) x ? cond : y"], "answer": "A", "topic": "Conditionals", "difficulty": "hard"},
    {"question": "What is the output? print('A' if 5 > 10 else 'B')", "options": ["A) A", "B) B", "C) True", "D) Error"], "answer": "B", "topic": "Conditionals", "difficulty": "hard"},
    {"question": "What happens if no condition in an if/elif chain is True and there's no else?", "options": ["A) Error", "B) Nothing runs", "C) First block runs", "D) Last block runs"], "answer": "B", "topic": "Conditionals", "difficulty": "hard"},

    # ---------------- LOOPS (10) ----------------
    {"question": "Which loop is used to iterate over a sequence?", "options": ["A) while", "B) for", "C) loop", "D) repeat"], "answer": "B", "topic": "Loops", "difficulty": "easy"},
    {"question": "What does range(5) generate?", "options": ["A) 1 to 5", "B) 0 to 4", "C) 0 to 5", "D) 1 to 4"], "answer": "B", "topic": "Loops", "difficulty": "easy"},
    {"question": "Which keyword exits a loop early?", "options": ["A) stop", "B) exit", "C) break", "D) end"], "answer": "C", "topic": "Loops", "difficulty": "easy"},
    {"question": "Which keyword skips to the next iteration?", "options": ["A) skip", "B) continue", "C) next", "D) pass"], "answer": "B", "topic": "Loops", "difficulty": "easy"},
    {"question": "What does a 'while' loop do?", "options": ["A) Runs once", "B) Runs a fixed number of times", "C) Runs while a condition is True", "D) Never runs"], "answer": "C", "topic": "Loops", "difficulty": "medium"},
    {"question": "What does range(2, 10, 2) generate?", "options": ["A) 2,4,6,8", "B) 2,4,6,8,10", "C) 2,3,4...10", "D) 0,2,4,6,8"], "answer": "A", "topic": "Loops", "difficulty": "medium"},
    {"question": "What is an infinite loop?", "options": ["A) A loop with no body", "B) A loop whose condition never becomes False", "C) A loop that runs once", "D) A syntax error"], "answer": "B", "topic": "Loops", "difficulty": "medium"},
    {"question": "What does 'pass' do inside a loop?", "options": ["A) Ends the loop", "B) Skips iteration", "C) Does nothing, acts as placeholder", "D) Causes an error"], "answer": "C", "topic": "Loops", "difficulty": "hard"},
    {"question": "What is the output? for i in range(3):\\n    print(i, end=' ')", "options": ["A) 1 2 3", "B) 0 1 2", "C) 0 1 2 3", "D) 3 2 1"], "answer": "B", "topic": "Loops", "difficulty": "hard"},
    {"question": "Can a for loop have an 'else' clause in Python?", "options": ["A) No, invalid syntax", "B) Yes, runs if loop completes without break", "C) Yes, runs only if break occurs", "D) Yes, but only in while loops"], "answer": "B", "topic": "Loops", "difficulty": "hard"},

    # ---------------- LISTS (10) ----------------
    {"question": "How do you create an empty list?", "options": ["A) list()", "B) []", "C) Both A and B", "D) {}"], "answer": "C", "topic": "Lists", "difficulty": "easy"},
    {"question": "What does len([1,2,3]) return?", "options": ["A) 2", "B) 3", "C) 4", "D) Error"], "answer": "B", "topic": "Lists", "difficulty": "easy"},
    {"question": "How do you access the first element of a list 'a'?", "options": ["A) a[1]", "B) a[0]", "C) a.first()", "D) a(0)"], "answer": "B", "topic": "Lists", "difficulty": "easy"},
    {"question": "Which method adds an item to the end of a list?", "options": ["A) add()", "B) append()", "C) insert()", "D) push()"], "answer": "B", "topic": "Lists", "difficulty": "easy"},
    {"question": "Are Python lists mutable?", "options": ["A) Yes", "B) No", "C) Only with tuples", "D) Only numbers"], "answer": "A", "topic": "Lists", "difficulty": "medium"},
    {"question": "What does a[-1] return for a = [10,20,30]?", "options": ["A) 10", "B) 20", "C) 30", "D) Error"], "answer": "C", "topic": "Lists", "difficulty": "medium"},
    {"question": "Which method removes and returns the last item of a list?", "options": ["A) remove()", "B) pop()", "C) delete()", "D) discard()"], "answer": "B", "topic": "Lists", "difficulty": "medium"},
    {"question": "What does a[1:3] return for a = [1,2,3,4,5]?", "options": ["A) [1,2]", "B) [2,3]", "C) [2,3,4]", "D) [1,2,3]"], "answer": "B", "topic": "Lists", "difficulty": "hard"},
    {"question": "What does list comprehension [x*2 for x in range(3)] produce?", "options": ["A) [0,2,4]", "B) [2,4,6]", "C) [0,1,2]", "D) Error"], "answer": "A", "topic": "Lists", "difficulty": "hard"},
    {"question": "What is the time complexity of checking 'x in list' for a large list?", "options": ["A) O(1)", "B) O(n)", "C) O(log n)", "D) O(n^2)"], "answer": "B", "topic": "Lists", "difficulty": "hard"},

    # ---------------- TUPLES (10) ----------------
    {"question": "How do you create a tuple?", "options": ["A) []", "B) {}", "C) ()", "D) <>"], "answer": "C", "topic": "Tuples", "difficulty": "easy"},
    {"question": "Are tuples mutable?", "options": ["A) Yes", "B) No", "C) Only strings", "D) Only numbers"], "answer": "B", "topic": "Tuples", "difficulty": "easy"},
    {"question": "How do you access the second item in tuple t = (1,2,3)?", "options": ["A) t[1]", "B) t[2]", "C) t(1)", "D) t.second()"], "answer": "A", "topic": "Tuples", "difficulty": "easy"},
    {"question": "What does len((1,2,3)) return?", "options": ["A) 2", "B) 3", "C) 4", "D) Error"], "answer": "B", "topic": "Tuples", "difficulty": "easy"},
    {"question": "How do you create a tuple with a single element?", "options": ["A) (5)", "B) (5,)", "C) [5]", "D) tuple(5)"], "answer": "B", "topic": "Tuples", "difficulty": "medium"},
    {"question": "Which is a valid use case for tuples over lists?", "options": ["A) Frequently changing data", "B) Fixed data that shouldn't change", "C) Sorting data", "D) Adding new elements often"], "answer": "B", "topic": "Tuples", "difficulty": "medium"},
    {"question": "What does tuple unpacking look like?", "options": ["A) a, b = (1, 2)", "B) a = b = (1,2)", "C) a & b = (1,2)", "D) (a,b) == (1,2)"], "answer": "A", "topic": "Tuples", "difficulty": "medium"},
    {"question": "Can a tuple contain a mutable object like a list?", "options": ["A) No, never", "B) Yes, tuples can contain lists", "C) Only with special syntax", "D) Only in Python 2"], "answer": "B", "topic": "Tuples", "difficulty": "hard"},
    {"question": "What method converts a list to a tuple?", "options": ["A) list.totuple()", "B) tuple(list)", "C) totuple(list)", "D) tup(list)"], "answer": "B", "topic": "Tuples", "difficulty": "hard"},
    {"question": "Why are tuples generally faster than lists for iteration?", "options": ["A) They're stored differently in memory and are immutable", "B) They use less RAM always", "C) They can't be iterated, so it's N/A", "D) There's no actual speed difference ever"], "answer": "A", "topic": "Tuples", "difficulty": "hard"},

    # ---------------- SETS (10) ----------------
    {"question": "How do you create an empty set?", "options": ["A) {}", "B) set()", "C) []", "D) ()"], "answer": "B", "topic": "Sets", "difficulty": "easy"},
    {"question": "Do sets allow duplicate values?", "options": ["A) Yes", "B) No", "C) Only numbers", "D) Only strings"], "answer": "B", "topic": "Sets", "difficulty": "easy"},
    {"question": "Which method adds an item to a set?", "options": ["A) append()", "B) add()", "C) insert()", "D) push()"], "answer": "B", "topic": "Sets", "difficulty": "easy"},
    {"question": "Are sets ordered in Python?", "options": ["A) Yes, always", "B) No", "C) Only with sort()", "D) Only small sets"], "answer": "B", "topic": "Sets", "difficulty": "easy"},
    {"question": "What does set([1,2,2,3]) return?", "options": ["A) {1,2,2,3}", "B) {1,2,3}", "C) [1,2,3]", "D) Error"], "answer": "B", "topic": "Sets", "difficulty": "medium"},
    {"question": "Which operator finds the union of two sets a and b?", "options": ["A) a & b", "B) a | b", "C) a - b", "D) a ^ b"], "answer": "B", "topic": "Sets", "difficulty": "medium"},
    {"question": "Which operator finds the intersection of two sets?", "options": ["A) a | b", "B) a & b", "C) a + b", "D) a * b"], "answer": "B", "topic": "Sets", "difficulty": "medium"},
    {"question": "What does a - b return for sets a and b?", "options": ["A) Items in both", "B) Items in a but not b", "C) Items in b but not a", "D) All unique items"], "answer": "B", "topic": "Sets", "difficulty": "hard"},
    {"question": "Can a set contain a list as an element?", "options": ["A) Yes", "B) No, because lists are unhashable", "C) Only empty lists", "D) Only with special import"], "answer": "B", "topic": "Sets", "difficulty": "hard"},
    {"question": "What does the symmetric_difference (a ^ b) return?", "options": ["A) Items common to both", "B) Items in a only", "C) Items in either a or b but not both", "D) Items in b only"], "answer": "C", "topic": "Sets", "difficulty": "hard"},

    # ---------------- DICTIONARIES (10) ----------------
    {"question": "How do you create an empty dictionary?", "options": ["A) []", "B) ()", "C) {}", "D) dict[]"], "answer": "C", "topic": "Dictionaries", "difficulty": "easy"},
    {"question": "How do you access a value for key 'name' in dict d?", "options": ["A) d.name", "B) d['name']", "C) d(name)", "D) d->name"], "answer": "B", "topic": "Dictionaries", "difficulty": "easy"},
    {"question": "Which method returns all keys of a dictionary?", "options": ["A) keys()", "B) values()", "C) items()", "D) get()"], "answer": "A", "topic": "Dictionaries", "difficulty": "easy"},
    {"question": "Which method safely gets a value without raising an error if missing?", "options": ["A) fetch()", "B) get()", "C) find()", "D) retrieve()"], "answer": "B", "topic": "Dictionaries", "difficulty": "easy"},
    {"question": "What does d.items() return?", "options": ["A) Only keys", "B) Only values", "C) Key-value pairs", "D) A list"], "answer": "C", "topic": "Dictionaries", "difficulty": "medium"},
    {"question": "Can dictionary keys be duplicated?", "options": ["A) Yes", "B) No, keys must be unique", "C) Only string keys", "D) Only in Python 2"], "answer": "B", "topic": "Dictionaries", "difficulty": "medium"},
    {"question": "Which data types can be used as dictionary keys?", "options": ["A) Only strings", "B) Only integers", "C) Any hashable/immutable type", "D) Any type including lists"], "answer": "C", "topic": "Dictionaries", "difficulty": "medium"},
    {"question": "What does {**d1, **d2} do?", "options": ["A) Compares two dicts", "B) Merges two dictionaries", "C) Deletes d1", "D) Causes an error"], "answer": "B", "topic": "Dictionaries", "difficulty": "hard"},
    {"question": "What is the output of a dict comprehension {x: x*2 for x in range(3)}?", "options": ["A) {0:0, 1:2, 2:4}", "B) [0,2,4]", "C) {0,1,2}", "D) Error"], "answer": "A", "topic": "Dictionaries", "difficulty": "hard"},
    {"question": "What happens if you access a missing key with d['x'] instead of d.get('x')?", "options": ["A) Returns None", "B) Returns 0", "C) Raises KeyError", "D) Returns empty string"], "answer": "C", "topic": "Dictionaries", "difficulty": "hard"},

    # ---------------- VARIABLES & DATA TYPES (10) ----------------
    {"question": "Which of these is a mutable data type?", "options": ["A) tuple", "B) list", "C) str", "D) int"], "answer": "B", "topic": "Variables & Data Types", "difficulty": "easy"},
    {"question": "What data type is True?", "options": ["A) int", "B) str", "C) bool", "D) float"], "answer": "C", "topic": "Variables & Data Types", "difficulty": "easy"},
    {"question": "Does Python require declaring variable types explicitly?", "options": ["A) Yes", "B) No", "C) Only for numbers", "D) Only for strings"], "answer": "B", "topic": "Variables & Data Types", "difficulty": "easy"},
    {"question": "What is the data type of 3.14?", "options": ["A) int", "B) float", "C) double", "D) decimal"], "answer": "B", "topic": "Variables & Data Types", "difficulty": "easy"},
    {"question": "What does type(5/2) return in Python 3?", "options": ["A) int", "B) float", "C) str", "D) Error"], "answer": "B", "topic": "Variables & Data Types", "difficulty": "medium"},
    {"question": "Which function converts a string to an integer?", "options": ["A) str()", "B) int()", "C) float()", "D) convert()"], "answer": "B", "topic": "Variables & Data Types", "difficulty": "medium"},
    {"question": "What is the value of None used for?", "options": ["A) Represents zero", "B) Represents an empty string", "C) Represents absence of a value", "D) Represents False"], "answer": "C", "topic": "Variables & Data Types", "difficulty": "medium"},
    {"question": "What does isinstance(5, int) return?", "options": ["A) True", "B) False", "C) 'int'", "D) Error"], "answer": "A", "topic": "Variables & Data Types", "difficulty": "hard"},
    {"question": "Why are strings immutable in Python?", "options": ["A) For memory efficiency and safety", "B) They aren't, they're mutable", "C) Because of syntax rules only", "D) They were mutable until Python 3"], "answer": "A", "topic": "Variables & Data Types", "difficulty": "hard"},
    {"question": "What is dynamic typing in Python?", "options": ["A) Variable types are fixed at declaration", "B) Variable types are determined at runtime", "C) Only functions can change type", "D) Python doesn't support typing"], "answer": "B", "topic": "Variables & Data Types", "difficulty": "hard"},

    # ---------------- STRING FUNCTIONS (10) ----------------
    {"question": "Which method converts a string to uppercase?", "options": ["A) upper()", "B) toUpper()", "C) capitalize()", "D) upperCase()"], "answer": "A", "topic": "String Functions", "difficulty": "easy"},
    {"question": "Which method removes whitespace from both ends of a string?", "options": ["A) trim()", "B) strip()", "C) clean()", "D) remove()"], "answer": "B", "topic": "String Functions", "difficulty": "easy"},
    {"question": "How do you find the length of a string s?", "options": ["A) s.length()", "B) len(s)", "C) s.size()", "D) length(s)"], "answer": "B", "topic": "String Functions", "difficulty": "easy"},
    {"question": "Which method splits a string into a list?", "options": ["A) split()", "B) divide()", "C) break()", "D) separate()"], "answer": "A", "topic": "String Functions", "difficulty": "easy"},
    {"question": "What does 'hello'.replace('h','j') return?", "options": ["A) hello", "B) jello", "C) hjllo", "D) Error"], "answer": "B", "topic": "String Functions", "difficulty": "medium"},
    {"question": "What does ' '.join(['a','b','c']) return?", "options": ["A) abc", "B) a b c", "C) ['a','b','c']", "D) Error"], "answer": "B", "topic": "String Functions", "difficulty": "medium"},
    {"question": "What does 'Python'[1:4] return?", "options": ["A) Pyt", "B) yth", "C) ytho", "D) Pyth"], "answer": "B", "topic": "String Functions", "difficulty": "medium"},
    {"question": "What does 'abc'.find('d') return?", "options": ["A) 0", "B) -1", "C) None", "D) Error"], "answer": "B", "topic": "String Functions", "difficulty": "hard"},
    {"question": "What is the output of f'{5+3}' using an f-string?", "options": ["A) '5+3'", "B) '8'", "C) Error", "D) 'five plus three'"], "answer": "B", "topic": "String Functions", "difficulty": "hard"},
    {"question": "What does 'Hello'.startswith('He') return?", "options": ["A) True", "B) False", "C) 'He'", "D) Error"], "answer": "A", "topic": "String Functions", "difficulty": "hard"},
]


