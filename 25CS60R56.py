import ply.lex as lex
import ply.yacc as yacc
import json
import sys

# Supported tags and attributes
SUPPORTED_TAGS = {
    "div": {"id", "class"},
    "p": {"id", "align", "class"},
    "a": {"id", "href", "target", "class"}
}

# ---------------- Lexer ----------------

tokens = (
    "LT", "GT", "SLASH", "EQUALS",
    "IDENT", "STRING", "TEXT"
)

t_LT     = r'<'
t_GT     = r'>'
t_SLASH  = r'/'
t_EQUALS = r'='

t_ignore = ' \t\r\n'

def t_STRING(t):
    r'"[^"]*"'
    t.value = t.value[1:-1]
    return t

def t_IDENT(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    return t

def t_TEXT(t):
    r'[^<>="/]+'
    return t

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    print("LEXER ERROR:", t.value[0], "at line", t.lineno)
    sys.exit(1)

lexer = lex.lex()

# Debug: dump lexer tokens
def dump_tokens(data):
    print("\n===== LEXER TOKENS =====")
    lexer.input(data)
    while True:
        tok = lexer.token()
        if not tok:
            break
        print(f"{tok.type:8} | {repr(tok.value)} | line {tok.lineno}")
    print("========================\n")

# ---------------- Parser ----------------

stack = []

def p_document(p):
    '''document : element'''
    print("REDUCE -> document")
    p[0] = p[1]

def p_element(p):
    '''element : start_tag content end_tag'''
    print("REDUCE -> element start_tag content end_tag")
    tag, attrs = p[1]
    p[0] = {
        "type": "ELEMENT",
        "tagName": tag,
        "attributes": attrs,
        "children": p[2]
    }

def p_content_multi(p):
    '''content : content node'''
    print("REDUCE -> content content node")
    p[0] = p[1] + [p[2]]

def p_content_empty(p):
    '''content :'''
    print("REDUCE -> content empty")
    p[0] = []

def p_node_element(p):
    '''node : element'''
    p[0] = p[1]

def p_node_text(p):
    '''node : TEXT'''
    print("REDUCE -> TEXT:", repr(p[1]))
    p[0] = {
        "type": "TEXT",
        "children": [],
        "value": p[1]
    }

def p_node_ident_text(p):
    '''node : IDENT'''
    print("REDUCE -> IDENT as TEXT:", repr(p[1]))
    p[0] = {
        "type": "TEXT",
        "children": [],
        "value": p[1]
    }

def p_start_tag(p):
    '''start_tag : LT IDENT attributes GT'''
    print("REDUCE -> start_tag", p[2], p[3])

    tag = p[2]
    attrs = p[3]

    if tag not in SUPPORTED_TAGS:
        raise SyntaxError(f"Unsupported tag <{tag}>")

    stack.append(tag)
    p[0] = (tag, attrs)

def p_end_tag(p):
    '''end_tag : LT SLASH IDENT GT'''
    print("REDUCE -> end_tag", p[3])

    if not stack:
        raise SyntaxError(f"Unexpected closing tag </{p[3]}>")

    open_tag = stack.pop()
    if open_tag != p[3]:
        raise SyntaxError(f"Mismatched closing tag </{p[3]}>")

    p[0] = p[3]

def p_attributes_multi(p):
    '''attributes : attributes attribute'''
    print("REDUCE -> attributes attributes attribute")
    for k in p[2]:
        if k in p[1]:
            raise SyntaxError(f"Duplicate attribute '{k}'")
    p[0] = {**p[1], **p[2]}

def p_attributes_single(p):
    '''attributes : attribute'''
    print("REDUCE -> attributes attribute")
    p[0] = p[1]

def p_attributes_empty(p):
    '''attributes :'''
    print("REDUCE -> attributes empty")
    p[0] = {}

def p_attribute(p):
    '''attribute : IDENT EQUALS STRING'''
    print("REDUCE -> attribute", p[1], "=", p[3])
    p[0] = {p[1]: p[3]}

def p_error(p):
    print("\nPARSER ERROR")
    if p:
        print("Token:", p.type)
        print("Value:", repr(p.value))
        print("Line:", p.lineno)
    else:
        print("Unexpected EOF")
    sys.exit(1)

parser = yacc.yacc(debug=True)

# ---------------- Main ----------------

def main():
    try:
        with open("input.html", "r", encoding="utf-8") as f:
            data = f.read()

        dump_tokens(data)

        print("===== PARSER TRACE =====")
        dom = parser.parse(data, lexer=lexer)
        print("========================")

        if stack:
            raise SyntaxError(f"Missing closing tag(s) for: {stack}")

        with open("output.json", "w", encoding="utf-8") as f:
            json.dump(dom, f, indent=2)

        print("\noutput.json generated successfully")

    except Exception as e:
        print("\nERROR")
        print(e)
        sys.exit(1)

if __name__ == "__main__":
    main()
