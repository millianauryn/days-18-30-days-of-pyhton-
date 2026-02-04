# Day 18 — Regular Expressions: Exercise Solutions

This file contains solutions to the exercises in Day 18: Regular Expressions.

## Exercises: Level 1

1) Most frequent word in the paragraph

Solution: count words after normalizing (remove punctuation, split on whitespace).

```py
from collections import Counter
import re

def most_frequent_words_in_paragraph(paragraph, n=1):
    # remove punctuation, make whitespace uniform
    cleaned = re.sub(r'[^A-Za-z0-9\s]', '', paragraph)
    words = cleaned.split()
    counts = Counter(words)
    # return list of (count, word) sorted by count desc then word
    most = counts.most_common(n)
    return [(cnt, w) for w, cnt in most]

paragraph = (
    'I love teaching. If you do not love teaching what else can you love. '
    'I love Python if you do not love something which can give you all the capabilities to develop an application what else can you love.'
)

print(most_frequent_words_in_paragraph(paragraph, n=3))
# Expected output: [(6, 'love'), (5, 'you'), (3, 'can')]
```

Notes: The expected most frequent word 1s "love" with 6 occurrences.

2) Distance between the two furthest particles

Solution: extract integers from the full text and compute max - min.

```py
import re

def max_distance_from_text(text):
    # find integers (including negatives)
    nums = [int(x) for x in re.findall(r'-?\d+', text)]
    if not nums:
        return 0
    return max(nums) - min(nums), sorted(nums)

text = (
    'The position of some particles on the horizontal x-axis are -12, -4, -3 and -1 in the negative direction, '
    '0 at origin, 4 and 8 in the positive direction.'
)

distance, sorted_points = max_distance_from_text(text)
print(sorted_points)
print('Distance =', distance)
# Expected: sorted_points = [-12, -4, -3, -1, 0, 4, 8] and Distance = 20
```

## Exercises: Level 2

1) Valid Python variable pattern

Requirements: variable names must start with a letter (A-Z, a-z) or underscore, followed by letters, digits or underscores.

```py
import re

pattern = re.compile(r'^[A-Za-z_][A-Za-z0-9_]*$')

def is_valid_variable(name: str) -> bool:
    return bool(pattern.match(name))

# Tests
print(is_valid_variable('first_name'))   # True
print(is_valid_variable('first-name'))   # False
print(is_valid_variable('1first_name'))  # False
print(is_valid_variable('firstname'))    # True
```

## Exercises: Level 3

1) Clean the given text and count the three most frequent words

Approach: remove non-alphanumeric characters except spaces, collapse spaces, and count words.

```py
from collections import Counter
import re

def clean_text(s: str) -> str:
    # remove non-alphanumeric characters except whitespace
    cleaned = re.sub(r'[^A-Za-z0-9\s]', '', s)
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    return cleaned

def most_frequent_words(cleaned: str, n: int = 3):
    words = cleaned.split()
    counts = Counter(words)
    return [(cnt, w) for w, cnt in counts.most_common(n)]

sentence = """%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. There $is nothing; &as& mo@re rewarding as educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s mo@tivate yo@u to be a tea@cher!?"""

cleaned_text = clean_text(sentence)
print(cleaned_text)
# Expected cleaned text:
# I am a teacher and I love teaching There is nothing as more rewarding as educating and empowering people I found teaching more interesting than any other jobs Does this motivate you to be a teacher

print(most_frequent_words(cleaned_text))
# Expected: [(3, 'I'), (2, 'teaching'), (2, 'teacher')]
```

---

If you prefer case-insensitive counting for the Level 3 exercise (so that 'I' and 'i' or 'Python' and 'python' are treated the same), convert the cleaned text to lower case before counting: `cleaned.lower()` before splitting.
