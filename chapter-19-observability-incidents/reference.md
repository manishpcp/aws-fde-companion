# Examples and expected output

Chapter 19. Reference examples from the manuscript.

## Listing 07

19.3 Lab / Step 3: Read the guard and the failure path. `ebook.md` lines 8980-8985.

```text
except Exception as error:  # excerpt from the tool dispatch error branch
    tool_failed, status = True, "error"
    output = {"error": type(error).__name__}
    log("tool_error", run_id=run_id, tool=name,
        error_type=type(error).__name__)
    emit(ToolErrors=1)
```
