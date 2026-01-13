# Mini HTML Parser and DOM Builder  

**Course:** CS69202 – Design Lab  
**Topic:** PLY (Python Lex–Yacc)

---

## 1. Introduction

This project implements a mini HTML parser for a restricted subset of the HTML language using **PLY (Python Lex–Yacc)**.  
The parser reads an input HTML file, validates its syntax and semantics, constructs a hierarchical DOM-like tree, and serializes the resulting structure into JSON format.

The implementation focuses on practical aspects of compiler design, including lexical analysis, context-free grammar parsing, abstract syntax tree construction, and semantic validation.

---

## 2. Supported HTML Subset

### 2.1 Supported Tags and Attributes

| Tag | Supported Attributes |
|----|----------------------|
| div | id, class |
| p | id, align, class |
| a | id, href, target, class |

Only the tags and attributes listed above are accepted. Any unsupported tag or attribute results in a parse-time error.

---

### 2.2 Attribute Rules

- Attributes are optional.  
- Attributes appear only in opening tags.  
- Attribute values must be enclosed in double quotes.  
- Attribute order is not significant.  
- Duplicate attributes on the same tag are not allowed.  
- Attributes not listed for a tag are rejected during parsing.

---

### 2.3 Text Content Rules

- Any character sequence between tags is treated as a text node.  
- Whitespace-only text nodes are ignored to avoid semantically meaningless nodes.  
- HTML entities, comments, scripts, and styles are not supported.

---

## 3. Input and Output Specification

### 3.1 Input

- Input is read from a file named `input.html`.  
- The file must conform to the supported HTML subset.

### 3.2 Output

- Output is written to a file named `output.json`.  
- The output represents the parsed DOM tree in JSON format.

---

## 4. DOM Node Structure

Each node in the output JSON follows the structure below:

```json
{
  "type": "ELEMENT" | "TEXT",
  "tagName": "string",
  "attributes": { "key": "value" },
  "children": [ Node ]
}
```

### Notes

- `tagName` is present only for ELEMENT nodes.  
- `attributes` is an empty object if no attributes are present.  
- TEXT nodes contain a `value` field and do not have children.

---

## 5. Lexer Design

The lexer is implemented using PLY’s `lex` module and produces the following tokens:

- Tag delimiters: `<`, `>`, `/`  
- Identifiers for tag and attribute names  
- String literals for quoted attribute values  
- Text content between tags  

Whitespace characters are ignored to simplify parsing and avoid generating unnecessary text nodes.

---

## 6. Grammar and Parsing Strategy

The parser is implemented using PLY’s `yacc` module with an LALR(1) grammar.

The core grammar structure is:

```
document → element
element  → start_tag content end_tag
content  → content node | ε
node     → element | TEXT | IDENT
```

This grammar supports:

- Nested elements  
- Empty elements  
- Mixed content (text and elements)  
- Proper matching of opening and closing tags  

---

## 7. Semantic Validation

The parser performs semantic checks during parsing and reports errors for the following cases:

- Unsupported tags  
- Invalid attributes for a given tag  
- Duplicate attributes within a tag  
- Missing closing tags  
- Mismatched opening and closing tags  
- Unquoted attribute values  
- Unexpected end of file  

Line numbers are included in error messages where applicable.

---

## 8. Debugging Support

For clarity and verification, the implementation includes:

- A lexer token dump showing all generated tokens  
- A parser trace showing grammar reductions  

These outputs help in understanding the parsing process and debugging invalid inputs.

---

## 9. How to Run

1. Place the HTML input in a file named `input.html`.  
2. Run the parser:

```bash
python 25CS60R56.py
```

- If the input is valid, `output.json` will be generated in the same directory.  
- If an error occurs, an appropriate message is printed and no output file is produced.

---

## 10. Files Included

- `25CS60R56.py` – Source code of the lexer, parser, and DOM builder  
- `input.html` – Sample input HTML file  
- `output.json` – Generated output file  
- `README.md` – Project documentation  

---

## 11. Conclusion

This project demonstrates the construction of a simple HTML parser using PLY, covering all major aspects of lexical analysis, parsing, semantic validation, and structured output generation. The implementation adheres strictly to the given constraints and specifications and is suitable for submission as part of the Design Lab assignment.

---

## Student Information

**Name:** Arobh Kumar  
**Roll Number:** 25CS60R56  
**Course:** M.Tech CSE  
**Semester:** 2  
**Institute:** IIT Kharagpur  
**Subject:** CS69202 – Design Lab  

---