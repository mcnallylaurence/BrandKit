# Carousel templates

Four carousels, ready to fill in. Each one is a single HTML file with the fonts, colors, and paper built in. Open it in a browser and you see the whole carousel.

**You edit the HTML, not a picture.** The words are real text, so every post stays sharp and comes out the same way each time.

![The four templates](preview.jpg)

| Template | Use it for | Slides | Cover |
|----------|------------|--------|-------|
| [`carousel-traditions.html`](carousel-traditions.html) | One Irish tradition and the story behind it | 7 | Cream |
| [`carousel-explained.html`](carousel-explained.html) | One real question couples ask, answered | 7 | Cream |
| [`carousel-couples.html`](carousel-couples.html) | A real Ladybird couple, mostly in photos | 8 | Green |
| [`carousel-story.html`](carousel-story.html) | How Ladybird started, or a fun fact about us | 7 | Pink |

[`examples/`](examples/) has the same four with finished wording, so you can see how long things run and how they sound. Photos are left out of the examples. Two slides there still have [brackets], because only the couple or the founders can fill them in.

## Making a post

These steps work for a person or a bot.

1. **Read [`usage/voice.md`](../usage/voice.md) first.** It is built on escape, and the word "magical" is never used.
2. **Copy a template** to `posts/your-post/your-post.html`. The one file is all you need. Put the photos next to it.
3. **Change the words.** Every piece of text has a name, like `data-field="headline"`. Replace what is between the tags, brackets included.
   - [`fields.json`](fields.json) lists every field on every slide, what goes there, and the most letters to use.
   - Anything marked `keep` stays as it is: the series name, the web address, the slogan.
   - In headlines, `<br>` sets where the line breaks. Move it so the lines are close to even.
4. **Change the photos.** Each one is marked `data-photo="1"`, `"2"`, and so on. Set `src` to your photo's file name, and write real `alt` text that says what is in the picture and where.
   - Photos crop to fill their frame. `object-position: 50% 30%` moves the crop up. Keep faces in.
   - Leave the size and place of the frame alone.
5. **Check it, then save the slides for Instagram.**

   ```bash
   pip install playwright && playwright install chromium   # once
   python3 templates/export.py posts/your-post/your-post.html
   ```

   It finds leftover brackets, missing photos, text that runs over, a wrong slide count, and words we never use. Then it saves each slide in a `png/` folder next to the file, because Instagram only takes pictures. Add `--scale 2` for double size. To change anything, go back to the HTML and run it again.
6. **Look at every slide** before it goes out, and check every fact, name, and date.

Here is one piece of text, before and after:

```html
<h1 class="quill" data-field="headline" style="font-size: 79px">[Your hook, in six<br>to ten words]</h1>
<h1 class="quill" data-field="headline" style="font-size: 79px">Why did Irish<br>brides wear blue?</h1>
```

## Inside each file

| Part | What it is |
|------|------------|
| First `<style>` block | The colors, which font goes where, and the layout |
| `<main>` | The slides, one `<section>` each. This is the part you edit |
| Last `<style>` block | The fonts, paper grain, shamrock, and swipe icon, built in as long lines of code. Leave it alone |

For bots: everything you need is above the line that says `BUILT IN`, in about the first 190 lines. Do not read or rewrite what comes after it. Make small replacements in the file instead of writing the whole file out again.

## What each slide does

| Slide | Job |
|-------|-----|
| Cover | Mostly photo. A short hook underneath, in six to ten words |
| Set the scene | Who, where, and why it is worth swiping |
| Labelled photo | Three short labels beside one photo |
| What happens | Three steps, or three times of day |
| The details | The real reading. Three short paragraphs someone would want to save |
| Surprising fact | One line they will repeat to a friend |
| Photo slides | No words, or almost none. Let them look |
| Wrap-up | One easy question, then the web address and slogan |

## Changing a slide's color

Change one word in the slide's class: `slide cream`, `slide green`, or `slide pink`. The text, the line, and the swipe icon follow.

- Each template keeps its own cover color, so the profile stays varied. Do not post the same template twice in a row.
- Two or three colors in a post, plus photos. Most slides are cream. The last slide is always green.

## Adding or removing a slide

Copy or delete a whole `<section>`. Then change the number of slides in the main tag, `<main style="--of: 7">`. The slide numbers and the line fill themselves in.

## Do not change

- The fonts, and which one goes where. Quill is for headlines and big numbers only
- The shamrock. It sits top right on the first and last slides, and nowhere else. Use `shamrock white` on a calm or dark photo, and `shamrock disc` when the corner is busy or pale
- The swipe icon. It is on every slide but the last
- The web address and slogan on the last slide
- The grain on the paper. Photos never get grain, color, or a tint

## Photos

Real Ladybird couples and real places, used with permission. One clear subject that still reads at thumbnail size. Keep faces out of the top right corner of the cover. More in [`usage/photography.md`](../usage/photography.md).

This repo is public. Do not commit a couple's photos or a finished post to it unless they have agreed. `posts/` is ignored by git for that reason.
