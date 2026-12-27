# AI Presentation Maker (Deckwright)

Version 5.0.0

An open source AI presentation design skill for ChatGPT and Claude. Create professional PowerPoint, Google Slides, and HTML presentations with custom visuals, animations, and cinematic transitions.

I wanted AI to be able to make presentations that actually look good, tell a story and still give the user control over the design. You can use the skill to make a presentation from scratch or improve slides you already have. You can also choose most of the visual details yourself or just let the AI decide.

## How to use it

Download the package you need from [Releases](https://github.com/Z0hr/ai-presentation-maker/releases). If your AI assistant supports custom skills, import the standalone skill ZIP or use the extracted skill folder. For a workspace that supports plugin uploads, there is also a plugin ZIP. Installation and available authoring tools depend on the platform.

To start, ask the assistant to use the presentation design skill. Tell it what you want to make and attach any relevant material.

## How the workflow works

1. **Understand the presentation.** It reads what you provided and asks up to four grouped questions if information is missing. The questions cover the format and duration, audience and purpose, visual references, and anything that needs to stay exactly as it is.
2. **Research and design.** It reviews your sources and references, then compares different visual directions. You can choose themes, colors, typography, borders, shapes, complexity, motion, media density and depth, or let it decide. There are visual and motion studies to help you see the options.
3. **Plan the slides.** It establishes what each slide needs to communicate and how the presentation should flow. It also plans the visuals, charts, transitions and animations around the actual content.
4. **Test the direction.** Before building the whole presentation, it checks representative slides and the hardest transition. This helps catch problems with readability, layout, media and motion early.
5. **Build and check the result.** It builds for the intended format, checks the slides and revises weak points. It should tell you what was actually verified and what still needs testing.

If you already gave it the information it needs, it should not ask you the same questions again. For a simple revision it should only work on the requested changes.

## How to make better presentations with AI

Context makes a big difference. Tell it what the presentation is about, who is going to see it, how much time you have and what you want them to take away.

If you have notes, data, an outline, a rubric, a brand guide or an existing presentation, attach those directly. For visual inspiration, find a few presentations, images or videos that you actually like. Explain what you like about them. If it is a particular transition in a video, include the timestamp if you can.

You do not need to know every design term. You can describe what you want to see. For example, have a diagram expand into a closer view on the next slide, or keep the animation subtle while people read a chart.

Also specify what it cannot change. If wording or data needs to stay exactly the same, say so. If you want it to make the remaining decisions, just tell it to choose for you.

An example prompt:

> Make a six slide presentation about how a camera lens focuses light. This is for a general audience and I have five minutes. Use HTML and make the diagrams do most of the explaining. I want a clean design with detailed motion where it helps explain the subject. Ask me only for information that would affect the result.

## Which format should I use?

HTML gives you the most flexibility for custom motion. PowerPoint (PPTX) is useful when you need editable slides and supported native animations. Google Slides is useful when other people need to collaborate on the deck.

Some effects are not available in every format. The skill should tell you when something requires a different implementation or cannot be verified.

## Tools and development

The visual studio generates an offline design board to help you choose the look of your slides. The motion studies can be opened in a browser. To generate the board, run:

```sh
python plugins/presentation-design/skills/presentation-design/scripts/design_studio.py board.html
```

Run `python package.py` to rebuild the two download packages. See [testing instructions](V5-TESTING.md) for the checks and remaining compatibility work.

This is the first public version. Versions 1 through 4 were developed privately. Examples of complete presentations will be added later.

Suggestions, issues and pull requests are welcome.

MIT license.
