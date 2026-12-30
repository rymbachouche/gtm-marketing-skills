# Launch with a plan, even when you are alone

**Type "We are launching X". These skills take you from the goal to the launch, check what you say, and
remember your corrections.** For founders, and for marketers who do everything themselves.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="images/launch-loop-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="images/launch-loop-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="images/launch-loop-wide-dark.svg">
  <img src="images/launch-loop-wide-light.svg" alt="Loop of 7 steps. 1. Goal: Does it add up? 2. Customer: Who can buy first? 3. Message: Would they repeat it? 4. Make: One page, one post 5. Check: Is it clear and true? 6. Launch: Can we go today? 7. Learn: What changes next? Then back to 2, with what you learned.">
</picture>

AI writes the first version. You decide, and you press publish. It waits for your yes before the page, and
again before anything becomes a rule.

They are 17 skills for [Claude Code](https://claude.com/claude-code). Codex support is early.

## Install

You need [Claude Code](https://claude.com/claude-code), [Node.js](https://nodejs.org) and
[Python 3](https://www.python.org/downloads/), which counts and checks dates.

1. Make a folder for your launch
2. Open Terminal (Mac) or PowerShell (Windows), type `cd` and a space, drag the folder in, press Enter
3. Paste this line and press Enter. It puts the 17 skills in that folder only:

```
npx -y skills add rymbachouche/gtm-marketing-skills --skill '*' -a claude-code -y
```

4. Type `claude`, press Enter, and say: "We are launching X"

Or as a Claude Code plugin, for all your projects:

```
claude plugin marketplace add rymbachouche/gtm-marketing-skills
claude plugin install gtm-marketing-skills@rymbachouche
```

## The launch loop

You do not have to remember these names. Say what you need, and `launch-plan` finds the next step.

| Step | Skill | What you get |
| --- | --- | --- |
| Leads the way | [launch-plan](skills/launch-plan/) | The first missing step, then one page: one buyer, one message, one date |
| 1. Goal | [goal-maths](skills/goal-maths/) | Your sales goal as a number for each week, and if it adds up |
| 2. Customer | [customer](skills/customer/) | Who to sell to first, who decides, and ten names to test it on |
| 3. Message | [message](skills/message/) | One sentence a customer could repeat |
| 4. Make | [make](skills/make/) | One page and one post |
| 5. Check | [message-check](skills/message-check/) | A five-second test, with the fixes. [Example](https://github.com/rymbachouche/ai-marketing-os/blob/main/examples/ai-startup-going-abroad/outputs/check.md) |
| | [claim-check](skills/claim-check/) | Your draft against your approved facts. [Example](https://github.com/rymbachouche/marketing-comms-second-brain/blob/main/examples/one-marketer/outputs/claim-check.md) |
| 6. Launch | [launch-day](skills/launch-day/) | Go or not yet, a plan for the day, and what to watch |
| 7. Learn | [learn](skills/learn/) | What the results say, and rules for next time |

**When you need them, around the loop**

| When | Skill | What you get |
| --- | --- | --- |
| Growth is slow and you don't know why | [growth-blocker](skills/growth-blocker/) | Up to 10 questions, then a first view of what is blocking you |
| You are the whole marketing team | [marketing-setup](skills/marketing-setup/) | Who does what: you, AI, an expert, or not now. [Try it in your browser](https://rymbachouche.github.io/marketing-comms-second-brain/) |
| It is a new country | [go-abroad](skills/go-abroad/) | A score on 15 areas, and four must-haves, before you pay for it. [See it say "not yet"](https://github.com/rymbachouche/ai-marketing-os/blob/main/examples/ai-startup-going-abroad/outputs/go-abroad.md) |
| An expert improves the draft | [expert-review](skills/expert-review/) | A brief for the expert, then rules from their corrections. [Example](https://github.com/rymbachouche/marketing-comms-second-brain/blob/main/examples/one-marketer/outputs/expert-review.md) |

## Extras

For after the launch, when there is more to keep track of.

| Skill | What you get |
| --- | --- |
| [fact-change](skills/fact-change/) | A number changed: what is now wrong in a folder of text or web files, in each language. [Example](https://github.com/rymbachouche/marketing-comms-second-brain/blob/main/examples/one-marketer/outputs/fact-change.md) |
| [coverage-brief](skills/coverage-brief/) | One page on the press: what matters, and who answers. [Example](https://github.com/rymbachouche/marketing-comms-second-brain/blob/main/examples/one-marketer/outputs/coverage-brief.md) |
| [ai-roadmap](skills/ai-roadmap/) | Your AI ideas, ranked: first, later, never. [Example](https://github.com/rymbachouche/marketing-comms-second-brain/blob/main/examples/one-marketer/outputs/ai-roadmap.md) |
| [impact-report](skills/impact-report/) | What AI changed this month, measured and estimated hours apart. [Example](https://github.com/rymbachouche/marketing-comms-second-brain/blob/main/examples/one-marketer/outputs/impact-report.md) |

## They share one folder

The skills read and write a `marketing/` folder in your project: your business, the launch, approved
facts, brand rules, decisions. You explain your business once. The files stay on your
computer. What Claude reads while you work is sent to Anthropic, as with any file you open in it.

## Who made this

[Rym Bachouche](https://github.com/rymbachouche), VP Marketing at CNTXT AI and founder of People of
Growth. Want the full setup, with memory and rules that load by themselves? See
[ai-marketing-os](https://github.com/rymbachouche/ai-marketing-os) for founders and
[marketing-comms-second-brain](https://github.com/rymbachouche/marketing-comms-second-brain) for a team of one.

A skill got something wrong? [Tell me](https://github.com/rymbachouche/gtm-marketing-skills/issues), in public.

## Rights

© 2026 Rym Bachouche. All rights reserved. You may install these skills, use them for your own team and
edit your own copy. Publishing, redistributing or reselling them needs written permission.
