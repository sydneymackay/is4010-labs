# Lab 02 CLI comparison journal

Do not include passwords, tokens, API keys, or complete authentication output.

## Tool check

### GitHub Copilot CLI

Installed and authenticated GitHub Copilot CLI version 1.0.83.

### Antigravity CLI

Installed and authenticated Antigravity CLI version 1.1.27.

## Shared task

### Shared prompt

Paste the exact prompt you submitted to both CLI tools.

```text
Write a Python function named count_vowels(text: str) -> int that counts a, e, i, o, and u without regard to case. Do not count y. Return only the function code and a brief explanation of your approach.
```

### Copilot CLI observations

Copilot suggested converting the full input string to lowercase and then counting characters that appear in "aeiou". The approach was short and easy to understand. I would want to verify that uppercase vowels are counted correctly after the lowercase conversion, that y is excluded, and that empty strings or strings with no vowels return 0. The solution seems straightforward and matches the required behavior.

### Antigravity CLI observations

Antigravity suggested creating a set containing both uppercase and lowercase vowels and then counting each character that appears in that set. I liked that it handled case without changing the original input string. I would verify that all five vowels are counted in either case, that y is never counted, and that inputs with no vowels return 0. The approach also appears to match the required behavior.

### Comparison

Both responses appear correct and satisfy the required behavior. Copilot converts the entire input string to lowercase and then checks each character against "aeiou", while Antigravity keeps the original string and checks characters against a set containing both lowercase and uppercase vowels. Copilot’s version is slightly shorter and easier to read, while Antigravity avoids creating a lowercase copy of the string. Both clearly exclude y and should return 0 when there are no vowels. I would choose the Copilot approach because it is more straightforward for this small function and easier for me to understand. I would still verify it with the provided tests before keeping it.

## Test-guided implementation

The automated tests showed that the three functions behaved correctly, but the journal still had required template text that needed to be replaced. The Python tests confirmed that make_greeting returned the exact required greeting, is_even correctly identified even and odd numbers, and count_vowels handled uppercase and lowercase vowels without counting y. I did not need to revise the function logic because the behavior tests passed. The main revision was completing the journal so the grader could verify the required comparison and reflection structure. After making those journal changes, I would rerun the tests to confirm that both the code and the documentation meet the lab requirements.

## Preferred tool combination

I currently prefer using a browser chat together with VS Code because the browser chat is easier for me to ask questions in normal language, while VS Code is better for actually editing and testing the code. GitHub Copilot inside VS Code could also be useful when I want suggestions directly while coding. The Copilot CLI and Antigravity CLI both worked, but I found them less convenient for a small assignment because I had to switch between the command line and the editor. I would probably use a CLI agent more often if I were working on a larger project where it could inspect several files and make changes across the repository.
