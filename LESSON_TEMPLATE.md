# Writing a lesson

In `tools/lessons.py`, copy one complete `add(...)` block and add a matching entry to `answers`. Use a unique lower-case slug with hyphens. Keep existing URLs stable.

1. Pick a topic using 0 for careers, 1 for placements, 2 for workplace skills, 3 for digital or 4 for study skills. Choose an icon from the list in `tools/build.py`.
2. Write a short title, estimated study time in minutes, a practical learning outcome and useful search terms.
3. Choose a source key from `sources` and the closest relevant T-SkiLL page key from `paths`. Check the exact published heading and explain its relevance in your own words. Add keys if needed.
4. Write an opening question and a short, standalone answer in the answers dictionary.
5. Explain three steps. Define unfamiliar words as they first appear. Use a worked example, an original practice task, a sample answer and three question-and-answer pairs.
6. Use UK English, original fictional examples and plain text. Keep external guidance separate from practice examples. Check important claims against current authoritative sources and avoid promises of marks or employment.
7. Rebuild and check the project as described in the README. Review keyboard navigation, narrow screens, printed answers and outgoing links.

The build automatically adds an independent guidance notice to every lesson. Write suggested activities as optional practice, distinguish examples from official requirements, and encourage students to verify information independently using reliable sources.
