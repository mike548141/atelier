---
action: adopt
description: Set atelier up for someone who is not its author, asking before every step, or change, update or take out what is already set up. Use when the person wants to adopt, install, set up, update or uninstall atelier on their own machine.
---

<!--
  ONE TEXT, NOT TWO (board 480/010). The steps live in ADOPT.md at the repo's
  root, because a session handed only the repo's address must be able to read
  them before anything is installed. This action is how a session that already
  has the plugin reaches the same text, so it holds no step of its own.
  tools/test_adopt.py runs the commands ADOPT.md gives and fails if this file
  starts to carry any.
-->

# Atelier — adopting it, changing it, taking it out

Read the whole of this file, then do what it says:

`${CLAUDE_PLUGIN_ROOT}/ADOPT.md`

(The same file, from this skill's base directory: `../../ADOPT.md`.)

Everything in it applies here, above all that each step is put to the person and
waits for their yes. What differs when the plugin is already in:

1. Read `~/.atelier/adopted.md` if it is there. It says what was set up before,
   from which clone. Show the person where things stand before offering a step.
2. With no record, work out where they are from *0. Look* and from `claude plugin
   marketplace list`, and say what you found. The plugin may have come straight
   from GitHub, with no clone. The tools and the onramp need one, so offer step 1
   first, then step 2 again: it points the plugin at the clone.
3. The words typed after the command (`$ARGUMENTS`) say what they want: a part to
   add, an update, or to take atelier out. With none, show the parts table, mark
   what is in place, and ask.

If this is the author's own machine, stop and say so: his setup is not made by
these steps.
