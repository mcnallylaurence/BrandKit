# Video graphics

Twelve graphics to lay over a video, made from the same paper, letters, and spacing as the [carousels](../templates/README.md). Someone who swipes a carousel and then watches a Reel should know it is the same company before they read a word.

![Every video graphic](preview.jpg)

Each one is an HTML file that becomes a see-through video. **You change the words, not the design.** The type sizes itself to fit.

## Pick the graphic

| You want to | Graphic | Headline font | Paper |
|---|---|---|---|
| Open the video | Title, `hook` | Ladybird Quill | Pink, with a green edge |
| Build up steps or tips as she talks | Building list, `checklist` | Bree Serif | Cream. The line she is saying now is green |
| Add one short note | Callout, `callout` | Bree Serif | Cream |
| Name a venue, town, or county | Place name, `loc` | Ladybird Quill | Green |
| Compare home with Ireland | Side by side, `versus` | Ladybird Quill | Home on cream, Ireland on green |
| Ask for comments | Question, `poll` | Ladybird Quill | Question on cream, answers on pink and green |
| Translate something said | Translation, `translation` | Bree Serif | Cream |
| Start a new part of the video | Chapter change, `chapter` | Ladybird Quill | Pink, full screen |
| Close with a question and the website | End card, `signoff` | Ladybird Quill | Green, full screen |
| Show her words | Captions, `captions` | Bree Serif | None |
| Mark a chapter in a YouTube video | YouTube chapter, `yt_chapter` | Ladybird Quill | Number on green, chapter on pink |
| Mark a big moment in a YouTube video | Big version, `yt_chapter_side` | Ladybird Quill | Pink with a green edge, left third |

The first ten are 1080 x 1920. The two YouTube ones are 3840 x 2160.

## Make one

In the LEA video pipeline, add a line to `GRAPHICS` in the video's `edl.py`. It uses these same templates. The guide is `brand_graphics.md` in the Edit Kit.

Anywhere else, use [`make.py`](make.py):

```bash
python3 video/make.py hook line1="How far ahead should" line2="you set a wedding date?" -o title.mov
python3 video/make.py loc place="Dunluce, County Antrim" --seconds 3 -o dunluce.mov
```

It checks the words first: too long, a long dash, or a word we never use. Then it saves a `.mov` to put on the track above your footage. [`fields.json`](fields.json) lists what each graphic takes and the most letters to use.

Read [`usage/voice.md`](../usage/voice.md) before you write the words.

## What makes them match the carousels

- **The same three papers**, cream, green, and pink, with the same grain. One ink on each.
- **The same fonts in the same jobs.** Quill for headlines and big numbers. Bree Serif for lists and short notes. Nunito for the small line underneath.
- **The title is a carousel cover turned over.** Paper across the top, and most of the screen is still the video.
- **Chapters count like slides do.** Give a chapter `of`, and the number moves to the foot with the line, like 2/5.
- **The end card is the last slide:** shamrock, question, web address, slogan.

## How they sit and move

- Big graphics are a band across the top of the screen. Small ones are a tab off the left edge. Nothing floats, so nothing needs a shadow.
- The title leaves room at the top for the app's own buttons, and stays inside Instagram's grid crop.
- Keep her face clear. Everything lives in the top third.
- Paper slides in from the edge it belongs to, words already on it, and slides back out. Full screens swipe in from the right, like a carousel.

## The building list

Every number is on screen from the start, and each line is filled in as she says it. People can see there is more coming, so they stay for it. Three to six lines. The line she is on is green, and the ones before it settle to cream.

## Changing the color

Most graphics take `paper`: cream, green, or pink. Change the title's paper from one video to the next so the profile stays varied, the same way the carousel covers do. The list, side by side, question, and end card keep the colors they have.

## Do not

- Put Ladybird Quill on lists, callouts, translations, or captions, numbers included
- Add shadows, underlines, check marks, dots between words, or a small line above a title
- Put color or a tint over the footage
- Retype the logo

Captions are the one place with anything behind the letters, because they sit on the video and not on paper: a soft dark glow with no offset.

This repo is public. Do not commit a couple's footage or a finished video to it.

## For bots

Make small replacements. In each template, everything you might change is a `{{FIELD}}` or sits in the page's own `<style>` block. The fonts and the paper are long lines of code in `templates/_lea_style.css`, and inside the two YouTube files. Do not read or rewrite those lines.
