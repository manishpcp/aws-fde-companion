# Chapter 11: Running agents in production

These are listings from the ebook. Use the chapter for context and dependencies. Some snippets need code or AWS resources from the original lab.

| Listing | Book section | Lines | File |
|---|---|---|---|
| ch11-01 | 11.1 Concept: sessions, isolation, memory and scaling / The path of one request | 4905-4921 | [diagrams/chapter-flow.mmd](diagrams/chapter-flow.mmd) |
| ch11-02 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 1: configure | 4996-4997 | [commands.md](commands.md#listing-02) |
| ch11-03 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 2: set up and test the rules | 5005-5006 | [commands.md](commands.md#listing-03) |
| ch11-04 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 3: implement memory | 5016-5034 | [python/load-memory-history.py](python/load-memory-history.py) |
| ch11-05 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 3: implement memory | 5040-5059 | [python/save-and-recall-memory.py](python/save-and-recall-memory.py) |
| ch11-06 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 4: read the entry point | 5069-5091 | [python/runtime-entrypoint.py](python/runtime-entrypoint.py) |
| ch11-07 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 4: read the entry point | 5099-5105 | [python/fragments/claim-write-guard.py.txt](python/fragments/claim-write-guard.py.txt) |
| ch11-08 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 5: review the infrastructure | 5113-5147 | [terraform/agent-runtime.hcl](terraform/agent-runtime.hcl) |
| ch11-09 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 6: package and deploy | 5157-5158 | [commands.md](commands.md#listing-09) |
| ch11-10 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 6: package and deploy | 5164-5168 | [build-examples/arm64-build.mk](build-examples/arm64-build.mk) |
| ch11-11 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 7: run the demonstration | 5176-5176 | [commands.md](commands.md#listing-11) |
| ch11-12 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 7: run the demonstration | 5184-5186 | [python/sdk-retry-configuration.py](python/sdk-retry-configuration.py) |
| ch11-13 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Expected result | 5194-5204 | [reference.md](reference.md#listing-13) |
| ch11-14 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Step 8: inspect what was stored | 5216-5224 | [commands.md](commands.md#listing-14) |
| ch11-15 | 11.3 Lab: deploy to AgentCore Runtime with Memory / Cleanup | 5245-5245 | [commands.md](commands.md#listing-15) |
