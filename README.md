# T-Lessons

Free, open-source lessons for T Level students in England. Freddie Sparrow runs T-Lessons personally as an independent, non-commercial educational project. It is independent of Freddie Sparrow Limited, the Department for Education, the UK Government and awarding organisations.

## Explore the project

Extract the ZIP before opening [index.html](index.html). All lessons, examples, self-checks, illustrations and styles work from this directory. External resources need an internet connection. The [lesson library](lessons.html) works without JavaScript. JavaScript adds search, topic filters and print controls. Search terms and answers stay on the page. There are no accounts or analytics.

The five topics are careers, placements, workplace skills, digital skills and study skills. Placement content is educational. The project does not offer recruitment, applications, placement listings, matching or management.

## Maintaining the site

The static files are ready to serve. There are no runtime dependencies or installation steps. The optional build tools use Python 3.10 or later with the standard library.

- Edit lesson text, activities, answers and related topics in [tools/lessons.py](tools/lessons.py). See [LESSON_TEMPLATE.md](LESSON_TEMPLATE.md).
- Edit shared HTML and the homepage in [tools/build.py](tools/build.py), policy and contact text in [tools/pages](tools/pages), and styles or interactions in [style.css](style.css) and [lessons.js](lessons.js).
- From this directory run `python -B tools/build.py` to regenerate all pages and text editions. This overwrites generated HTML and Markdown. Remove the old HTML and Markdown separately when retiring or renaming a lesson and preserve incoming links.
- Run `python -B tools/check.py` to check internal links, summaries and discovery files. To preview using HTTP, run `python -m http.server 8000 --bind 127.0.0.1` and visit [localhost](http://127.0.0.1:8000/).
- The configuration uses [tlessons.co.uk](https://tlessons.co.uk/). Preserve CNAME and .nojekyll when using the existing GitHub Pages setup. If forking for a different domain, change the domain settings, canonical and social URLs, robots, sitemap and publisher details.

## CV builder

[cv-builder.html](cv-builder.html) is adapted from the open-source [Student CV Maker code](https://github.com/freddiesparrowlimited/studentcvmakerpublic), copyright 2026 Freddie Sparrow Limited, under the Apache License 2.0. Keep [NOTICE](NOTICE) and the copyright headers. T-Lessons runs its own copy. The form is in [tools/cv-builder.inc](tools/cv-builder.inc), the behaviour in [cv.js](cv.js) and the screen and print styles in [cv.css](cv.css). The original option to remember a CV in the browser was removed, so the page stores nothing. Update the privacy and cookie notices before changing that.

## Search and machine-readable editions

[tools/discovery.py](tools/discovery.py) creates the XML sitemap, robots file, JSON-LD, Markdown versions, [llms.txt](llms.txt) and [llms-full.txt](llms-full.txt) from the same lesson text. Each lesson has a canonical HTML URL and links to its Markdown equivalent. The sitemap lists the canonical HTML pages only. Rebuild after editing the lessons to keep editions consistent.

## Optional services

Each lesson points to a related title in [T-SkiLL](https://tskill.co.uk/), an independent revision service. Browsers that support text fragments can highlight the title on its topic page. The titles provide context for further study. Some cover a related skill in a different setting.

[Student CV Maker](https://studentcvmaker.co.uk/) is a separate service operated by Freddie Sparrow Limited, of which Freddie Sparrow is a director. External sites have their own terms and privacy policies. Listing them does not imply endorsement or partnership.

## Contributions

Suggestions and voluntary contributions are welcome. Keep examples original and fictional. Never include personal information, confidential material, live assessment questions or student records. Report concerns privately using the [contact page](contact.html).

The [Apache License 2.0](LICENSE) applies to the covered project materials. It does not grant trademark rights or imply that a fork is endorsed. External websites retain their own terms.

© 2026 Freddie Sparrow.

## Privacy and publication checks

Read the [privacy notice](privacy.html), [cookie notice](cookies.html), [terms](terms.html), [educational disclaimer](disclaimer.html), [safeguarding](safeguarding.html) and [accessibility statement](accessibility.html). Report privacy and security issues privately as described in [SECURITY.md](SECURITY.md). Do not publish ICO certificates containing private addresses, credentials or private correspondence. Before publishing, run the offline checks and verify live hosting, mail, cookie and international-transfer settings; source checks alone do not verify provider configuration or historical commits.
