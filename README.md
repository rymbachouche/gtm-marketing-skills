# Launch with a plan, even when you are alone

**Explain what you do, out loud or in writing. Or give your website, your pitch deck or your plan. These skills then take you from the
goal to the launch, check what you say, and remember your corrections.** For founders, and for marketers who do everything themselves.

## It starts with you

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="images/start-with-you-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="images/start-with-you-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="images/start-with-you-wide-dark.svg">
  <img src="images/start-with-you-wide-light.svg" alt="Four short parts: you, what you know, your business, what you need. Then the work is shared out: AI prepares and you check, AI prepares and an expert improves, only you.">
</picture>

Say "Get to know me", then pick the easiest way:

- **Talk.** Turn on the microphone and explain what you do and who you are, as you would to a friend. In Claude Code, type `/voice` first
- **Give it what you have.** Your website link, your pitch deck, your plan, your CV
- **Or just answer.** Four short parts, 15 to 20 minutes, and you can stop after any of them

It tells you what it understood, you correct it, and it asks only what is missing. Every skill then reads your answers. A designer and a
salesperson get different plans, because each one can check different parts of the AI's work.

A PDF works best: save a PowerPoint, a Word file or your LinkedIn profile as one. The AI can't listen to a recorded voice note: speak live, or
paste the text. What you say or give is sent to the AI you use, so leave out customer names, ID and bank details.

In a hurry? Skip it and say "We are launching X".

## Then it leads your launch

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="images/launch-loop-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="images/launch-loop-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="images/launch-loop-wide-dark.svg">
  <img src="images/launch-loop-wide-light.svg" alt="Loop of 7 steps. 1. Goal: Does it add up? 2. Customer: Who can buy first? 3. Message: Would they repeat it? 4. Make: One page, one post 5. Check: Is it clear and true? 6. Launch: Can we go today? 7. Learn: What changes next? Then back to 2, with what you learned.">
</picture>

AI writes the first version. Nothing goes out on its own: you approve it, and you publish it. It also asks you before it writes the page, and
before it turns a correction into a rule.

There are 22 skills, made for [Claude Code](https://claude.com/claude-code). A skill is a set of instructions for one job, such as writing a launch page. Codex support is early.

## Install

You need [Claude Code](https://claude.com/claude-code) on a paid Claude plan, [Node.js](https://nodejs.org) and
[Python 3](https://www.python.org/downloads/), which counts and checks dates.

1. Make a folder for your launch
2. Open Terminal (Mac) or PowerShell (Windows), type `cd` and a space, drag the folder in, press Enter
3. Paste this line and press Enter. It puts the 22 skills in that folder only:

```
npx -y skills add rymbachouche/gtm-marketing-skills --skill '*' -a claude-code -y
```

4. Type `claude`, press Enter, and say: "Get to know me"

Or as a Claude Code plugin, for all your projects:

```
claude plugin marketplace add rymbachouche/gtm-marketing-skills
claude plugin install gtm-marketing-skills@rymbachouche
```

## The launch loop

You do not have to remember these names. Say what you need, and `launch-plan` finds the next step.

| Step | Skill | What you get |
| --- | --- | --- |
| Start | [get-to-know-me](skills/get-to-know-me/) | One page about you: who you are, what you can check yourself, what you sell, what you need |
| Your guide | [launch-plan](skills/launch-plan/) | The first missing step, then one page: one buyer, one message, one date |
| 1. Goal | [goal-maths](skills/goal-maths/) | Your sales goal as a number for each week, and if it adds up |
| 2. Customer | [customer](skills/customer/) | Who to sell to first, who makes the buying decision, and ten people to test your choice on |
| 3. Message | [message](skills/message/) | One sentence a customer could repeat |
| 4. Make | [make](skills/make/) | One page and one post |
| 5. Check | [message-check](skills/message-check/) | A five-second test, with the fixes. [Example](https://github.com/rymbachouche/ai-marketing-os/blob/main/examples/ai-startup-going-abroad/outputs/check.md) |
| | [claim-check](skills/claim-check/) | Is your draft true? It compares it with the facts you approved. [Example](https://github.com/rymbachouche/marketing-comms-second-brain/blob/main/examples/one-marketer/outputs/claim-check.md) |
| 6. Launch | [launch-day](skills/launch-day/) | Go or not yet, a plan for the day, and what to watch |
| 7. Learn | [learn](skills/learn/) | What the results say, and rules for next time |

**When you need them, around the loop**

| When | Skill | What you get |
| --- | --- | --- |
| Growth is slow and you don't know why | [growth-blocker](skills/growth-blocker/) | Up to 10 questions, then a first view of what is blocking you |
| You are the whole marketing team | [marketing-setup](skills/marketing-setup/) | Who does what: you, AI, an expert, or not now. [Try it in your browser](https://rymbachouche.github.io/marketing-comms-second-brain/) |
| It is a new country | [go-abroad](skills/go-abroad/) | Are you ready? A score on 15 areas, and four things you must have, before you spend money there. [See it say "not yet"](https://github.com/rymbachouche/ai-marketing-os/blob/main/examples/ai-startup-going-abroad/outputs/go-abroad.md) |
| A customer or a partner wrote to you | [reply](skills/reply/) | Every question answered, in one short message you send yourself |
| It looks wrong and you don't know why | [critique](skills/critique/) | The eye of the expert you name, the three things that hurt most, and the fix for each |
| You change a page that is already online | [go-live](skills/go-live/) | What changes, who said yes to the new look, and a way back |
| You want to close the chat, or go on in a new one | [wrap-up](skills/wrap-up/) | What is really saved, what is not, and one page for the next chat |
| An expert improves the draft | [expert-review](skills/expert-review/) | A brief for the expert, then rules from their corrections. [Example](https://github.com/rymbachouche/marketing-comms-second-brain/blob/main/examples/one-marketer/outputs/expert-review.md) |

## Extras

For after the launch, when there is more to keep track of.

| Skill | What you get |
| --- | --- |
| [fact-change](skills/fact-change/) | A number changed: what is now wrong in a folder of text or web files, in each language. [Example](https://github.com/rymbachouche/marketing-comms-second-brain/blob/main/examples/one-marketer/outputs/fact-change.md) |
| [coverage-brief](skills/coverage-brief/) | What the press said about you, on one page: what matters, and who should answer. [Example](https://github.com/rymbachouche/marketing-comms-second-brain/blob/main/examples/one-marketer/outputs/coverage-brief.md) |
| [ai-roadmap](skills/ai-roadmap/) | Your AI ideas, ranked: first, later, never. [Example](https://github.com/rymbachouche/marketing-comms-second-brain/blob/main/examples/one-marketer/outputs/ai-roadmap.md) |
| [impact-report](skills/impact-report/) | What AI changed this month. Hours you measured and hours you guessed are kept apart. [Example](https://github.com/rymbachouche/marketing-comms-second-brain/blob/main/examples/one-marketer/outputs/impact-report.md) |

## They share one folder

The skills read and write a `marketing/` folder in your project: who you are, your business, the launch, approved
facts, brand rules, decisions. You explain your business once. The files are saved on your
computer. If your folder is on GitHub, say yes when it offers to keep `marketing/` out. What Claude reads while you work is sent to
Anthropic, so leave out customer names, ID and bank details.

## Who made this

[Rym Bachouche](https://github.com/rymbachouche), VP Marketing at CNTXT AI and founder of People of
Growth. Want a memory and rules that load by themselves? See
[ai-marketing-os](https://github.com/rymbachouche/ai-marketing-os) for founders and
[marketing-comms-second-brain](https://github.com/rymbachouche/marketing-comms-second-brain) for a team of one.

A skill got something wrong? [Tell me](https://github.com/rymbachouche/gtm-marketing-skills/issues), in public.

## Rights

© 2026 Rym Bachouche. All rights reserved. You may install these skills, use them for your own team and
edit your own copy. Publishing, redistributing or reselling them needs written permission.
