# Pulse (.pulse) Language Specification v1.0

Pulse is a high-density, machine-readable UI markup language designed for agentic workflows. It maps HTML tags and Tailwind CSS utilities to fixed-width 4-character hexadecimal tokens to minimize token consumption and maximize LLM context efficiency.

---

## 1. Core Syntax

A Pulse node consists of four structural segments:

```
[TagHex]:[UtilityHex1],[UtilityHex2][ [Children] | [LiteralContent] ]
```

### Delimiters

| Symbol | Name              | Description                                               |
|--------|-------------------|-----------------------------------------------------------|
| `:`    | Bridge            | Separates the Tag from the Utility payload                |
| `,`    | Utility Separator | Separates individual 4-char hex utility tokens            |
| `[` `]`| Scope             | Defines nesting. Replaces closing tags                    |
| `\|`   | Literal           | Switches the parser from Hex mode to Raw Text mode        |
| `;`    | Sibling           | Separates multiple elements at the same nesting level     |
| `~`    | Escape            | Wraps unmapped/arbitrary Tailwind classes (e.g., `~top-[13px]~`) |

---

## 2. Token Mapping Logic

Mappings start from `10000`, assign tokens to tags first, then continue assigning tokens to classes.

---

## 3. Examples

### Simple Button

**React:**
```html
<button class="flex p-4 bg-blue-600 text-white rounded">Submit</button>
```

**Pulse:**
```
2000:A000,B004,C002,C500,D000|Submit
```

### Nested Layout (Dashboard Sidebar)

**React:**
```html
<nav class="flex flex-col p-4 bg-white">
  <h2 class="font-bold">Dashboard</h2>
  <button class="p-2">Settings</button>
</nav>
```

**Pulse:**
```
0005:A004,B004,C000[1002:D200|Dashboard;2000:B002|Settings]
```

---

## 4. LLM Operational Rules

- Never include spaces unless they are within a `|` literal block.
- Never write closing tags; use `]` to terminate the current scope.
- If a utility is unknown, wrap the raw string in `~` (e.g., `~cursor-pointer~`).
- Prioritize nesting over flat structures to minimize sibling separators.
