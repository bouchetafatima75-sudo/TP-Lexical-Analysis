
import re
from collections import Counter

KEYWORDS = {"if", "else", "while", "int", "float"}

TOKEN_SPECIFICATION = [
    ("COMMENT", r"//[^\n]*"),
    ("REAL", r"\d+\.\d+"),
    ("INTEGER", r"\d+"),
    ("IDENTIFIER", r"[A-Za-z_][A-Za-z0-9_]*"),
    ("OPERATOR", r"==|!=|<=|>=|[+\-*/<>]"),
    ("ASSIGNMENT", r"="),
    ("SEPARATOR", r"[;,(){}]"),
    ("WHITESPACE", r"\s+"),
    ("INVALID", r"."),
]


def lexical_analysis(source_code):
    tokens = []
    errors = []

    pattern = "|".join(
        f"(?P<{name}>{regex})"
        for name, regex in TOKEN_SPECIFICATION
    )

    line = 1
    column = 1

    for match in re.finditer(pattern, source_code):
        token_type = match.lastgroup
        lexeme = match.group()

        current_line = line
        current_column = column

        if token_type in ("COMMENT", "WHITESPACE"):
            pass

        elif token_type == "INVALID":
            errors.append(
                f"Lexical error: '{lexeme}' "
                f"at line {line}, column {column}"
            )

        else:
            if token_type == "IDENTIFIER" and lexeme in KEYWORDS:
                token_type = "KEYWORD"

            tokens.append({
                "type": token_type,
                "lexeme": lexeme,
                "line": current_line,
                "column": current_column
            })

        if "\n" in lexeme:
            line += lexeme.count("\n")
            column = len(lexeme.rsplit("\n", 1)[-1]) + 1
        else:
            column += len(lexeme)

    return tokens, errors


if __name__ == "__main__":

    source = """int x = 10; // initialize x
float y = 2.5;

if (x >= 10) {
    x = x - 1;
}
"""

    tokens, errors = lexical_analysis(source)

    print("TOKENS:")
    for token in tokens:
        print(token)

    print("\nLEXICAL ERRORS:")
    if errors:
        for error in errors:
            print(error)
    else:
        print("No lexical errors.")

    print("\nTOKEN STATISTICS:")
    statistics = Counter(token["type"] for token in tokens)

    for token_type, count in statistics.items():
        print(f"{token_type}: {count}")

    print("\nTOTAL TOKENS:", len(tokens))
