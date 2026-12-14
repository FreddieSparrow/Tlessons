# Testing a piece of code

[T-Lessons](https://tlessons.co.uk/testing-software.html) · Digital · 20 min

Choose test data, check the limits of a rule and catch a boundary error.

**Independent guidance:** This lesson provides optional, general educational guidance only. The suggested activities, methods and examples are not mandatory instructions or official assessment requirements. Before relying on this guidance, carry out your own independent research and verify relevant information using reliable sources. Follow the applicable requirements of your college, employer and awarding organisation. T-Lessons does not replace official educational or professional guidance. [Educational disclaimer](https://tlessons.co.uk/disclaimer.html).

## What is boundary value testing?

Boundary value testing checks how a rule behaves at and around its limits. For an integer range, compare expected and actual results just below, at and just above each limit.

## Can you find the missing seat?

### 1. Write down the rule

A booking accepts a whole number of seats from 1 to 6 inclusive. Inclusive means both limits are allowed. The number has already been checked to be an integer. For this task we are testing the range check only. Decide your expected answers before reading the code.

### 2. Try the edges

A normal input such as 3 should pass. At the lower boundary try 0, 1 and 2. At the upper boundary try 5, 6 and 7. Record the input, expected result and actual result in separate columns. Compare each row.

### 3. Trace the condition

The code uses 1 <= seats < 6. Read it as “at least 1 and less than 6”. Substitute each number. A failure means the actual result differs from the rule. Change the condition, repeat the failed test, then run the others again to check for regressions.

## Worked example

Input 0 — expect reject, actual reject. Pass.  
Input 3 — expect accept, actual accept. Pass.  
Input 6 — expect accept, actual reject. Fail.  
Input 7 — expect reject, actual reject. Pass.  
The corrected check is 1 <= seats <= 6.

## Your turn

A different rule accepts whole numbers from 5 to 10 inclusive. The condition is 5 < value <= 10. List six boundary inputs and predict which one fails the test.

### Sample answer

Try 4, 5, 6, 9, 10 and 11. The rule should reject only 4 and 11. The code also rejects 5, so the test for 5 fails. Change the first comparison to <= and repeat all six tests.

## Quick self-check

### Why would testing only 3 seats miss the error?

Both the intended rule and the faulty condition accept 3.

### Does a correctly rejected input count as a failed test?

No. A test passes when the actual result matches the expected result.

### What else would you test if the input came from a text box?

Check blank input, letters and decimals separately. Those cases test input handling before the integer range check.

## Further reading

[Python – Unit testing reference](https://docs.python.org/3/library/unittest.html)

Optional revision on T-SkiLL — [Creating Test Data and Test Plans](https://tskill.co.uk/t-levels/digital-software-development/introduction-to-programming#:~:text=Creating%20Test%20Data%20and%20Test%20Plans). Compare the inputs in your plan with the boundaries of the rule.

Check reliable sources and applicable requirements before relying on this guidance.
