# M02-E09 — Dependency injection and a testable agent

Companion files for the episode *Dependency Injection and a Testable Agent*: the two example
scripts shown on screen, the code the exercise starts from, and its correction.

## What is inside

| File | What it shows |
| --- | --- |
| `examples/ex08_inversion_vs_injection.py` | A report that receives its outbox (injection), then one that declares the shape it needs (inversion). |
| `examples/ex09_overengineered.py` | Anti-pattern: a formatter class, a factory and a registry around one format, next to the plain function. |
| `exercises/exercise_inject_a_sender/starter.py` | The code the exercise starts from: an agent whose `ask()` sends the request itself. |
| `solutions/exercise_inject_a_sender/solution.py` | The correction shown in the episode. |

## Requirements

Python 3.14. The scripts use only the standard library. The exercise's real sender uses
`urllib` and is never called by the examples: the agent is exercised offline with a fake.

## How to follow along

Run an example from the `examples` folder, for example `python ex08_inversion_vs_injection.py`.
A comment such as `# -> True` shows what the line prints.

## Exercise — Inject a sender into the agent

The agent's `ask()` method builds its request, then sends it itself with `urllib`: a concrete
dependency built inside the method, so no test can run it offline. In
`exercises/exercise_inject_a_sender/starter.py`, invert and inject that dependency, then write
a fake for the tests:

- `Agent(*, memory, client, model, tools, send)`: `send` is required and keyword-only, a
  callable that receives the request dictionary returned by `build_request()` and returns the
  decoded JSON response.
- `ask(user_text)` builds the request (which records the user message), calls `send`, reads
  `response["choices"][0]["message"]["content"]`, records it with `record_reply()` and returns
  it. If `send` raises, the exception propagates unchanged: the user message stays recorded and
  no assistant reply is recorded.
- `ScriptedSender(replies)`, a hand-written fake: `send(request)` appends the request to
  `self.requests` and returns the next reply in the chat-completions shape.
- Move the `urllib` code into `http_send(request)`, the real sender, and write the composition
  root `build_agent(*, api_key, model="small-chat")`: a memory with the system message
  "Be concise.", a `ChatClient(api_key=api_key)`, no tools and `send=http_send`.
- Keep the client, the memory, the tools, `build_request()`, `record_reply()` and `run_tool()`
  exactly as given.

Hint: `ask()` needs only a few lines: build, send, read, record, return.

## Solution

The `solutions/` folder holds the correction shown in the episode. Try the exercise first: the
solution is there to compare your reasoning, not to replace it.
