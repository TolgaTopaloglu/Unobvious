---
name: design-critic
description: Have a finished web page reviewed by an independent critic subagent. Runs only when the user types /unobvious:design-critic.
argument-hint: "[sonnet|opus|haiku|fable] (empty = the current model)"
disable-model-invocation: true
---

# /design-critic

Argument given by the user: `$ARGUMENTS`

1. **Choose the model:**
   - If the argument is `sonnet`, `opus`, `haiku` or `fable`, start the subagent with that model (`model` parameter).
   - If the argument is empty, **don't pass** `model` at all; the subagent uses the model active in this session.
   - If it is anything else, tell the user the valid options and continue with the current model.

2. **Find the page:** Use the address of the page worked on in this session
   (a running dev server or an HTML file). If you can't find it, ask the user.

3. **Start the subagent:** Use the `unobvious:design-critic` agent type. Put this in the task:
   - The page address
   - The path to `design-notes.md` in the project root (if it exists)
   - The page's purpose and audience (one sentence)
   - The **full (absolute) path** of `../unobvious/checklist.md`, relative to this skill's folder

   During this command the main agent takes no screenshots and doesn't pass its own visual test results to the subagent, so the review stays independent.

4. **Show the report:** Pass the subagent's report to the user as is, in the user's language, stating at the top which model was used.
   Then ask the user which problems to fix. **Don't fix anything without approval.**
