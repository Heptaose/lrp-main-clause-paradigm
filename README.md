# LRP (Left-Right-Receiving Parameter) Main Clause Paradigm

> *30 70 between 0 100  -> true*  
> *1 2 . . . 99 100 sum  -> 5050*

Would you write code like this? What would happen if code truly read and wrote as naturally as you speak?

**LRP (Left-Right-Receiving Parameter) Main Clause Paradigm** is a minimal and elegant syntax convention — or rather, an expression paradigm. Following the principle of least change, it allows any function to be called in the natural order of "subject (left arguments) + verb (function) + object (right arguments)".

- No new keywords, no complex parsers, no sacrifice in readability
- Just a tiny marker (`$`) on parameter names
- Implementable in almost any language with a simple preprocessor

## Why "Minimal Wonder"

When you first saw `30 70 between 0 100`, did you think:  
*"Shouldn't all functions be this natural?"*

LRP hands the power of language design to every programmer — or rather, reminds you that you always could.

## Examples

Pure LRP (pseudocode):
```text
name define($lr_lower = null, $lr_upper,
            lower = 0, upper = 100):
    if lr_lower == null: lr_lower = lr_upper
    return (lower <= lr_lower <= lr_upper) && (lr_lower <= lr_upper <= upper)
```

Python version:
```python
# Python does not allow `$` in identifiers, so we use `lrp_` prefix instead
@lrp_converter("lrp_")
def between(lrp_lower: int | float,
            lrp_upper: int | float,
            lower: int | float = 0,
            upper: int | float = 100) -> bool:
    return lower <= lrp_lower <= lrp_upper and lrp_lower <= lrp_upper <= upper

# Native-like simulation using Python syntax (py-special LRP):
[30, 70] - between                 # True (using default 0, 100)
[30, 70] - between - [10, 80]      # False

# Pure LRP (using the lrp_evalier preprocessor on strings)
lrp_evalier("30 70 between")            # True (using default 0, 100)
lrp_evalier("30 70 between 10 80")      # False
```

Parameters marked with the `$` prefix receive values from the left; other parameters come from the right.

## Current Status

- ✅ Concept formalized (April 3, 2026)
- ✅ Implemented in HeptScript (Lark parser → AST)
- ✅ Minimal Python/JS examples ready (see `examples/`)
- ⚠️ Precedence: layered precedence with parentheses grouping; ambiguous cases may exist — solutions welcome

## How to Use LRP in Your Language

You can implement LRP in **any language that supports expressions and allows code transformation** with a simple transformation process:

1. Parse the call: `left_arg1 left_arg2 ... verb right_arg1 right_arg2 ...`
2. Look up the verb (function) and inspect its parameter names
3. Handle parameters prefixed with `$` (or another designated prefix)
4. Call the function

See the runnable Python and JavaScript examples in `examples/`.

## Why LRP

> *"It hands the language designer's power to ordinary users, and levels most of the barriers."*

With LRP, you are no longer limited to built-in infix operators or the rigid `func(...)` prefix syntax. You can create **domain-specific verbs** that read like the problem domain itself.

- Test assertion: `expected result should be 42`
- Data query: `products where price > 100 take 10% off`
- Math: `x plus y over 2`

## Next Steps

- [ ] Preprocessor libraries for Python, JavaScript, Rust, etc.
- [ ] VSCode syntax highlighting extension
- [ ] Academic paper

## Get Involved

- ⭐ Star this repo to show you like the idea
- 🐛 Open an issue to ask questions or suggest improvements
- 🔁 Share the example `30 70 between 0 100` with friends
- ✍️ Create your own LRP verb and show us

## FAQ

**Q: Can LRP be used for statements (e.g., `if`, `for`)?**  
A: LRP is designed for **expression-level** function calls, not as a replacement for control flow keywords. (Though if you reduce them to expressions — that's a different story 😉)

**Q: Do I need a special compiler?**  
A: No. A simple source-to-source transformation (or even a regex-based preprocessor) is sufficient.

**Q: Is LRP related to LR parsers?**  
A: No. LRP stands for Left-Right-Receiving Parameter. The name comes from the `$` prefix representing left-received parameters.

**Q: What about ambiguity like `a b c d`?**  
A: LRP does not change the language's underlying parsing rules. You can use parentheses or define verb precedence (like in any language that allows it).