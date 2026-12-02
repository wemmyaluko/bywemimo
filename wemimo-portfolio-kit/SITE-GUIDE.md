# bywemimo.com — site guide

The finished website is in the **`site/`** folder. That folder is what you upload. Everything else in
this kit (design-reference, content, this guide) is for reference only.

## Things you still need to fill in (search the files for `TODO: Wemimo`)

1. ~~Contact form~~ Replaced by the Cal.com booking calendar (see below).
2. ~~[Organization name]~~ Done (University of Northern Iowa, CIEP).
3. **Courses placeholder card**: `site/learning-design.html`. It's hidden until you set
   `SHOW_COURSES = true` at the top of `site/js/lessons.js`.
4. **"Asking for a Raise by Email" handouts**: in `site/js/lessons.js`, add the file names once the
   PDFs are in `site/assets/docs/`. Until then the buttons say "Coming soon".
5. **Slide PDFs**: `site/assets/slides/`. The four decks are in place now. New decks go here too.

## Booking calendar (Cal.com)

The Contact page shows your Cal.com calendar: https://cal.com/aluko-wemimo-mldjk3/30min

- **Change your hours, questions, or meeting length** in your Cal.com account. The website updates
  by itself; no re-upload needed.
- **Use a different event**: in `site/contact.html`, find `aluko-wemimo-mldjk3/30min` (it appears twice)
  and replace both with the part of your new link after `cal.com/`. Then re-upload the site.
- Bookings and visitors' answers arrive by email and on your Google Calendar.

## Your course: Write Your Way In

The course lives at `site/courses/write-your-way-in/` (online at bywemimo.com/courses/write-your-way-in/).
It no longer needs Articulate.

- **All the course text** (lessons, activities, quiz questions, answers, feedback) is in
  `site/courses/write-your-way-in/course-data.js`. Open it in Notepad to fix a word, then re-upload.
  Easiest: tell Claude what to change.
- The pass mark for each self-check is 80%. Learners' progress is saved in their own browser.
- The card on the Learning Design page is in `site/learning-design.html` (search for "Write Your Way In").
- The course is complete with four modules and a course summary.
- **Final essay submit button:** it currently opens an email to you. To use a Google Form instead, send Claude the form link.

## Books page

- Page: `site/books.html` (menu item "Books", after Learning Design, on every page and in the footer).
- It sells **No Code, No Stress** through Selar: https://selar.com/9663w85gv5
- Images: `site/assets/images/book-no-code-cover.jpg` and `book-no-code-mockup.jpg`.
- **When the launch offer ends**, change the "Price" line in `site/books.html` to "₦10,000 / $24 / £19"
  and remove "· Launch price" from the small label at the top. Or tell Claude.
- To add *Flagged* or another book, send Claude its Selar link.
- Copies of the pages from before the Books page was added are in `before-books-page/` (not for upload).

## Webinar page

- Page: `site/webinar.html` (menu item "Webinar", highlighted, after Contact on every page).
- It is now a **recap** of the 28 November 2026 webinar: speakers, takeaways, attendee quotes, audience
  questions and photos. Registration and the Luma embed have been removed.
- To remove the menu item later, delete the line `<li><a class="nav-cta" ...>Webinar</a></li>` from
  each page. To add a recording, send Claude the link.

## Deploy (GitHub + Vercel)

The site lives in your GitHub repository, and Vercel is connected to it. Every time a change reaches
GitHub, Vercel rebuilds the site by itself, usually within a minute. There's no upload step on Vercel.

**When this guide says "re-upload", it means: get the changed files into GitHub.** Two ways:

- **On github.com (no software needed):** open your repository, go to the folder that matches the file
  (for example `assets/images/` for a photo), click **Add file → Upload files**, drop the files in, and
  click **Commit changes**. Uploading a file with the same name replaces the old one.
- **From a copy of the repository on your computer:** copy the changed files in, then commit and push
  (GitHub Desktop is the easiest way, or ask Claude).

Then check it worked:

1. Go to https://vercel.com, open the project, and look at **Deployments**. The newest one should say
   **Ready** (a red **Error** means the build failed; click it to see why).
2. Open the live site and click around. If you still see the old version, refresh with Cmd+Shift+R.

Notes:

- Upload the files to the same paths they have inside `site/`. If your repository has the site files at
  the top level (no `site` folder), `site/webinar.html` goes at the top, `site/css/styles.css` in `css/`, and so on.
- `vercel.json` turns on clean addresses, so `bywemimo.com/webinar` works as well as `/webinar.html`.
- `.htaccess` is ignored by Vercel. It only matters on an Apache host.

## Connect bywemimo.com

If the domain already opens your site, skip this.

1. In Vercel, open the project → **Settings → Domains** → type `bywemimo.com` → **Add**.
   Add `www.bywemimo.com` too when Vercel offers it.
2. Vercel shows the DNS records to add. Log in to the company where you bought bywemimo.com
   (GoDaddy, Namecheap, etc.), open the DNS settings for the domain, and add exactly what Vercel lists.
   It's usually an **A record** for `@` and a **CNAME** for `www`.
3. Wait (usually under an hour, sometimes up to 24 hours). Vercel then turns on HTTPS automatically,
   and the domain shows **Valid Configuration** in **Settings → Domains**.

## Add a new lesson

1. Put the handout PDFs in `site/assets/docs/` (use names without spaces, e.g. `Lesson-Plan-Idioms.pdf`).
2. Put the slide deck PDF in `site/assets/slides/` (e.g. `idioms-slides.pdf`).
3. Open `site/js/lessons.js`. Copy one whole `{ ... }` lesson block, paste it after the last one,
   and put a comma between them. Change the title, tags, description, file paths, and slide colors.
4. Save, open `site/learning-design.html` in your browser to check, then re-upload the `site` folder.

When there are more than 6 lessons, filter buttons (by skill) appear above the cards automatically.
If a lesson has no slide file yet, set `file: ""` in its `slides` and the button reads "Slides coming soon".

## Edit text

All words are plain HTML in the `site/*.html` files. Open one in any text editor (Notepad or VS Code),
change the words between the tags, save, and re-upload. Colors, fonts, and spacing are in
`site/css/styles.css` at the top, under `:root`. The "Sunset" accent colors (teal, gold, berry) and the
back-to-top button styles are in the section headed "Sunset accents"; the button itself is added by `js/main.js`.

**Home page (editorial design)** — styles under "Home page (editorial)" in `styles.css`; they apply only to
`index.html` (its `<html>` tag has `class="ed"`). Headings use Cormorant Garamond, text uses Figtree.
- Sections are `<section class="ed-split">`: half photo, half text. Add `ed-split--flip` to put the photo on the left.
- To change a photo, edit the `<img src="...">` inside that section's `ed-split__media`.
- Logo strip: the `<ul class="ed-logos">` list; logos live in `site/assets/images/logos/`.
- Numbers that count up: any number at the start of a `glance__value` (e.g. "6 courses") counts up automatically.- Visitors who turn on "reduce motion" on their device see everything still, with no animation.

## Replacing a photo

- **Home page portrait:** `headshot-cutout.webp` and `headshot-cutout.png` (your Canva cut-out with a see-through background). `headshot.jpg` is still used as the preview image when your site is shared on social media.
- **About page photo:** `about_crop.webp` / `about_crop.jpg` (a tighter crop of `about_table.jpg`).

Replace the `.jpg` in `site/assets/images/` with the same file name. Each photo also has a `.webp` copy,
which browsers load first, so **replace both**: convert your new photo to WebP with the same name
(free at https://squoosh.app). If you skip the WebP, also delete that photo's `<source ... .webp>` line
in the HTML page, or visitors will still see the old photo.
