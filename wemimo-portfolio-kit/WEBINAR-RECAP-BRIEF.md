# Webinar recap page brief: Building Tech Products That Listen

**For Claude Code:** Turn `site/webinar.html` from an upcoming-event page into a past-event recap page. Use the content below. Keep the site's existing look: reuse the classes and components already in `site/css/styles.css` (`hero-band`, `eyebrow`, `lead`, `webinar-meta`, `reveal`, `band-dark`, the card styles used on other pages). Add new CSS only where nothing existing fits, and add it to `styles.css`. Keep the header, nav and footer exactly as they are. Keep the "Webinar" menu item on every page; the page is now a record of the event.

Remove:
- The "Register now" button.
- The Luma registration embed and the whole "Reserve your free spot" section.
- Every sentence in the future tense ("will show", "you'll get").

Also update `<title>` and the meta description to say this is a recap of a past event. Check the page at mobile width (375px) and desktop width.

Anything marked **[CONFIRM]** must be checked by Wemimo before the page goes live. Leave it out if she hasn't confirmed it.

---

## Page order

1. Hero (past event)
2. At a glance (stats)
3. The speakers and their talks
4. Key takeaways
5. What attendees said (testimonials)
6. Ideas from the audience
7. Who it was for (the existing audience section, renamed)
8. Photos from the session, then the flyer
9. Closing box: "Missed it? Join the next one"

---

## 1. Hero

- **Eyebrow:** Past event · Saturday, 28 November 2026
- **Title (H1):** Building Tech Products That Listen
- **Subtitle:** A framework for multilingual users
- **Intro paragraph:**
  On 28 November 2026, three speakers from language, technology and business met online to ask a simple question: why do so many apps misunderstand the way people really speak? We looked at how people actually talk to apps, what multilingual learners and users experience, and what product teams can change to build technology that listens to everyone.
- **Meta list** (reuse `webinar-meta`):
  - **Date:** Saturday, 28 November 2026
  - **Format:** Free live webinar on Google Meet, 80 minutes
  - **Audience:** Developers, tech professionals, business owners, educators and students
  - **Host:** Wemimo Aluko
- **Buttons:**
  - Primary: "Get notified about the next webinar". Link it to the newsletter link already in the footer.
  - Secondary: "Download the flyer (PDF)". Link: `assets/docs/Webinar-Flyer-28-November.pdf`, as now.
- **Image on the right:** `webinar-speakers-slide.jpg` (see section 8).

---

## 2. At a glance

Six stat cards, each with a big number and a small label:

| Number | Label |
|---|---|
| 49 | people registered |
| 24 | people in the live room at its peak |
| 5 | countries: Nigeria, Burkina Faso, USA, Canada and the UK |
| 3 | expert speakers |
| 4.4 / 5 | average session rating |
| 100% | of feedback respondents likely to apply what they learned |

Lay these out as a responsive grid: 3 × 2 on desktop, 2 columns on mobile.

Small note under the row, in muted text: *Ratings from the post-event feedback form.*

---

## 3. The speakers and their talks

Three cards, each with a round photo, the speaker's name, their talk title in bold, and a short summary. Order them as they spoke on the day.

The photos are already in `site/assets/images/`:
- `webinar-moussa.jpg`
- `webinar-pelumi.jpg`
- `webinar-wemimo.jpg`

Each is 560 × 560. Make `.webp` versions to match the other images on the site.

**Moussa Barry**
- **Talk:** The learner and user experience: *When Apps Don't Understand Us*
- **Summary:** Moussa looked at voice assistants such as Siri and Alexa through the eyes of language learners and multilingual users. He drew on peer-reviewed research to show where speech technology struggles with accents and varieties of English, and argued that apps should aim to understand people (intelligibility), not to make them sound "native".

**Oluwapelumi Adebanji**
- **Talk:** Building products for multilingual users
- **Role:** AI innovation and business developer
- **Summary:** Pelumi asked why people still struggle to use technology. His answer: too much information, too many steps, and products that aren't built for how people think. He argued that teams should design with people, not just features, so that products work for multilingual users in real life.

**Wemimo Aluko** (host)
- **Talk:** How people really talk to apps
- **Summary:** Wemimo showed that mixing languages in one sentence is normal. Examples included Nigerian Pidgin, Yoruba–English, and Dioula–French from Burkina Faso. She then showed how most apps still expect users to stick to one language, and closed with the business case for building for real speech, plus practical steps product teams can take on Monday morning.

---

## 4. Key takeaways

Four short points, laid out as numbered cards or a simple list:

1. **Mixing languages is normal, not an error.** Millions of people switch between languages in a single sentence, and products should expect it.
2. **Understanding matters more than accent.** Apps should aim to understand people as they speak, not push them towards one "standard" accent.
3. **Test with real voices.** Build test sets from the languages, accents and mixed speech your users actually use, and track errors language by language.
4. **Listening is good business.** Products that understand more people reach more customers and build more trust.

---

## 5. What attendees said

Testimonial cards: the quote in larger text, with the person's first name underneath. All of these attendees said yes when the form asked: "May we quote your feedback (with your first name)?" Use **first names only**, no surnames and no emails. The quotes are copied exactly as written.

> "It was really good and very insightful. The speakers, the topics and the real world examples were relatable and enlightening. Thank you for putting this together and well done. I look forward to more of this!"
> **— Taiwo**

> "I found this session like a big opportunity for innovation. Thank you for sharing."
> **— Patrice**

> "The speakers really do well, I enjoy the sessions."
> **— Azeezat**

Then add one speaker quote, styled differently (for example, a wide card with a "Speaker" label). Moussa posted it publicly after the event:

> "We had some great discussions. Thank you Wemimo for organizing this. Great questions and contributions from participants as well. Stay tuned for further research-informed discussions about AI and languages."
> **— Moussa Barry, speaker**

Below the cards, a small highlight line:
*Each of the three talks was picked as "most valuable" by at least 5 of the 7 people who answered the feedback form.*

---

## 6. Questions and ideas from the audience

This section shows the audience took an active part. Split it into two parts.

**Part A: "Questions from the room"** (from the live chat, shown without names):
- How can cultural differences influence the adoption of a multilingual technology framework in Nigeria?
- How can we train AI models to understand Nigeria's less-represented indigenous languages?
- How can we resolve the data issue?

**Part B: "Ideas we're taking forward"**, as two cards. Both people agreed to be quoted.

- **Daouda** suggested that voice products give a clear visual or sound cue (a chime) to show when the device starts and stops listening, so users know when to speak.
- **Salahudeen** asked how AI can tell apart words that look or sound alike but mean different things across Nigerian languages. He suggested a wider research direction: an AI-powered multilingual framework to bridge communication across Nigeria's languages, in education, healthcare, business and government.

---

## 7. Who it was for

Keep the existing "Who should attend" section with its five cards. Change:
- **Heading:** "Who it was for"
- **Intro line (new):** "The session was built for five groups. Here's what each could take away."
- Keep the five audience cards as they are.

---

## 8. Event flyer and photos

Show a small gallery of three photos from the live session, with captions. The files are already in `site/assets/images/`. Attendee names and faces are blurred; only the speakers can be seen. Make `.webp` versions too.

| File | Caption |
|---|---|
| `webinar-speakers-slide.jpg` | Opening the session: our three speakers, from language, technology and business |
| `webinar-moussa-presenting.jpg` | Moussa Barry on why inclusive design is possible, and why it pays off |
| `webinar-pelumi-presenting.jpg` | Oluwapelumi Adebanji: "Why do people still struggle to use technology?" |

Use one of these photos (suggestion: `webinar-speakers-slide.jpg`) as the hero image in section 1, in place of the flyer.

Below the gallery, show the flyer smaller, with the caption "The original event flyer".

---

## 9. Closing box: "Missed it? Join the next one"

Use the existing `band-dark` style.

- **Heading:** Missed it? Join the next one
- **Text:** "Sign up to hear about future sessions, or get in touch if you'd like me to speak to your team, class or organisation."
- **Buttons:**
  - "Join the newsletter": the newsletter link from the footer.
  - "Invite me to speak": links to `contact.html`.

---

## Notes for Wemimo (not for the page)

- **Pacing:** one attendee said the session felt rushed and some information was lost. Next time, try fewer slides per talk, share the slides beforehand, and leave a short pause after each section. This is internal feedback, so don't publish it.
- **Adetola** answered "Maybe" to being quoted, so their comment isn't used.
- **Sitemap:** after the page is updated, update the date for `/webinar` in `site/sitemap.xml`.
