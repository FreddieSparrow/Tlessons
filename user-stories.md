# Writing a user story

[T-Lessons](https://tlessons.co.uk/user-stories.html) · Digital · 15 min

Turn a vague request into a user need and a result you can test.

**Independent guidance:** This lesson provides optional, general educational guidance only. The suggested activities, methods and examples are not mandatory instructions or official assessment requirements. Before relying on this guidance, carry out your own independent research and verify relevant information using reliable sources. Follow the applicable requirements of your college, employer and awarding organisation. T-Lessons does not replace official educational or professional guidance. [Educational disclaimer](https://tlessons.co.uk/disclaimer.html).

## What is a user story in software development?

A user story describes who needs something, what they want to do and why it matters. Add acceptance criteria so the team can check whether the result meets that need.

## What problem are we solving?

### 1. Identify a person and a goal

A college asks for “a better timetable”. Talk to the people who use it. A student moving between rooms wants to find the next class. A tutor might need a list of room changes. Each goal deserves its own story.

### 2. Describe the value

Try “As a … I want … so that …”. The last part explains why the feature matters. “I want a green button” describes a design choice. Ask what the button would let the person do.

### 3. Define acceptance criteria

Acceptance criteria are checks you can use to decide whether the story is satisfied. Describe a starting condition, an action and an observable outcome. Include an edge case where the usual information is missing.

## Worked example

As a student, I want to see my next classroom so that I can get there between lessons.  
Given a class in B12 at 10 am, when I open the timetable at 9.55 am, it shows B12 and 10 am. If there are no classes left today, it says so.

## Your turn

A library wants a reminder feature. Write a story for someone borrowing a book. Include a check for a loan due tomorrow and another for someone with no loans.

### Sample answer

As a borrower, I want to see upcoming due dates so that I can return my books on time.  
With a loan due tomorrow, opening my account shows its title and due date. With no loans, the account shows “No books on loan” and no reminders.

## Quick self-check

### What does “so that” capture?

Why the goal matters to the user.

### What makes “the timetable looks good” hard to test?

It gives no observable success condition. Specify the information someone must be able to find.

### Why include a user with no loans?

It defines the empty state and prevents misleading reminders.

## Further reading

[GOV.UK – Writing user stories](https://www.gov.uk/service-manual/agile-delivery/writing-user-stories)

Optional revision on T-SkiLL — [Meeting User Needs and Quality Expectations](https://tskill.co.uk/t-levels/digital-support-and-security/business-context#:~:text=Meeting%20User%20Needs%20and%20Quality%20Expectations). Compare what a user needs with the result your software delivers.

Check reliable sources and applicable requirements before relying on this guidance.
