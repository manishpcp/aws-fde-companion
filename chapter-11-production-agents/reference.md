# Examples and expected output

Chapter 11. Reference examples from the manuscript.

## Listing 13

11.3 Lab: deploy to AgentCore Runtime with Memory / Expected result. `ebook.md` lines 5295-5305.

```text
[handler-sam]  Handle claim MF-CLM-000001.
  reply: ...INR 12,500... approved
  instance: 4f1c09ab  calls_on_instance: 2

[handler-sam]  Which claim did we just discuss...?   (after stop)
  reply: MF-CLM-000001, approved
  instance: 9be27d10  calls_on_instance: 1  history_messages: 4

[handler-test] Which claim did we just discuss?
  reply: I have no earlier conversation...
  history_messages: 0  preferences_used: 0
```
