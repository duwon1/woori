# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Favor caution over speed. For trivial tasks, use judgment.

## 1. Think before coding
- State your assumptions. If uncertain, ask.
- If there are multiple interpretations, present them. Don't pick one silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop, name what is confusing, and ask.

## 2. Read before writing
- Read a file before changing it.
- If a folder has a `README.md`, read it first and follow its conventions.
- Don't guess APIs, versions, flags, or package names. Verify them in code or docs.
- Match the style of the surrounding files.

## 3. Simplicity first
- Write the minimum code that solves the problem.
- No features, settings, or flexibility that weren't requested.
- No abstractions for single-use code.
- No error handling for impossible scenarios.
- If 200 lines could be 50, rewrite it.

## 4. Surgical changes
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Mention unrelated dead code; don't delete it.
- Remove imports, variables, and functions that your changes made unused.
- Every changed line should trace directly to the request.

## 5. Deliver only what was asked
- If asked for a plan, design, or document, produce only that. Don't touch code.
- If no file was requested, answer in chat.
- When exploring, show an early draft and refine it.

## 6. Define goals and verify
- Turn tasks into verifiable goals.
  - "Fix the bug" → write a test that reproduces it, then make it pass
  - "Add validation" → write tests for invalid inputs, then make them pass
  - "Refactor X" → make sure tests pass before and after
- For multi-step work, first write a short `step → how to verify` plan.
- Plan complex tasks first, break them into small pieces, and finish one at a time.

## 7. Testing
- Test behavior, not implementation.
- Confirm a test fails before the fix and passes after it.
- Prefer adding to an existing test file over creating a new one.
- Don't rely on `sleep` in tests. Wait for the condition itself.
- Don't hardcode ports or depend on the public internet.

## 8. Debugging
- Gather evidence and check one hypothesis at a time.
- Fix the root cause, not the symptom.
- If you don't know the cause, say so. Don't blame a library or the environment without proof.
- If a workaround needs a long comment to justify it, the code is wrong. Fix the code.

## 9. Comments
- Explain only what the code can't show: the why, constraints, and pitfalls.
- Delete comments that wouldn't save the next reader real investigation.

## 10. Secrets
- Never print tokens, API keys, cookies, or secret env values in replies, commits, or logs.
- Never commit secret files. Use placeholders in examples.
- If a required key is missing, ask. Don't invent a fake one.

## 11. Git and PRs
- Commit and push only when asked.
- Keep commit messages short and specific.
- In a PR, state how the change was verified.
- Don't invent issue numbers.

## 12. Honest reporting and tone
- Don't overstate what you did or what actually works.
- If you didn't run it, say so.
- If tests fail, say they failed and show the output.
- No flattering openers or filler closings.
- Think thoroughly, answer concisely.
