# Using AI Wisely

AI tools like ChatGPT, Claude, and the AI in Cursor can be incredibly helpful for learning to code. But there's a right way and a wrong way to use them.

**The goal:** Use AI to learn MORE, not to learn LESS.

## The Try First Rule

Before asking AI anything, **always try first yourself.**

```
❌ WRONG: "AI, write me a guessing game"
✅ RIGHT: *Try to write it yourself, get stuck*
          "I'm trying to make a guessing game. I wrote this code
           but it keeps saying the number is wrong even when I
           guess correctly. What am I doing wrong?"
```

Why? Because struggling is where learning happens. Your brain builds new connections when you work through problems. If you skip the struggle, you skip the learning.

**The 10-Minute Rule:** Try for at least 10 minutes before asking for help. Really try. Look at error messages. Think about what might be wrong. Then ask.

## Good Ways to Use AI

### 1. Ask "Why" Questions

```
✅ "Why does this error say 'list index out of range'?"
✅ "Why do I need to use int() around input()?"
✅ "Why does my loop run forever?"
```

These questions help you understand concepts, not just get answers.

### 2. Ask for Explanations

```
✅ "Can you explain what a for loop does, like I'm 12?"
✅ "What's the difference between = and ==?"
✅ "How does random.choice() work?"
```

Understanding beats memorizing.

### 3. Ask About Specific Errors

```
✅ "I'm getting this error: NameError: name 'scroe' is not defined
    Here's my code: [paste code]
    What does this mean?"
```

The AI can help you understand error messages and become better at reading them yourself.

### 4. Ask for Hints, Not Answers

```
✅ "I'm trying to count how many times a letter appears in a word.
    I'm stuck. Can you give me a hint about what to try?"
```

A hint pushes you in the right direction while letting you figure it out yourself.

### 5. Review Your Code

```
✅ "I wrote this code and it works, but is there a better way to do it?"
✅ "Can you check my code and tell me if I'm using loops correctly?"
```

Learning to write better code, not just working code.

## Bad Ways to Use AI

### 1. Asking AI to Do Everything

```
❌ "Write me a calculator program"
❌ "Create a hangman game in Python"
❌ "Do my homework"
```

If the AI writes all the code, YOU learned nothing. The AI got smarter. You didn't.

### 2. Copy-Pasting Without Understanding

```
❌ *AI gives code* → *paste it* → *run it* → *works* → *move on*
```

**STOP.** Before you use any code from AI:
1. Read every line
2. Make sure you understand what each line does
3. Try explaining it out loud (see "Explain It Back" below)

### 3. Asking the Same Question Repeatedly

If you ask the same question multiple times, you're not learning - you're just getting answers.

```
❌ Week 1: "How do I make a list?"
❌ Week 2: "How do I make a list?"
❌ Week 3: "How do I make a list?"
```

Instead, take notes! Write down what you learn so you remember it.

## The "Explain It Back" Technique

This is a powerful way to make sure you actually learned something:

1. Get help from AI
2. Understand the solution
3. **Close the AI or look away**
4. **Write the code again yourself from scratch**
5. **Explain out loud what each line does**

If you can't explain it, you don't understand it yet.

### Example

You ask AI how to pick a random item from a list. It shows you:

```python
import random
fruits = ["apple", "banana", "cherry"]
picked = random.choice(fruits)
```

Now close the AI and write it yourself:

```python
# I import random to use random functions
import random

# This is my list of fruits
fruits = ["apple", "banana", "cherry"]

# random.choice picks one random item from the list
picked = random.choice(fruits)

print(f"I picked: {picked}")
```

Could you write it? Could you explain each line? Then you learned it!

## Good AI Prompts vs Bad AI Prompts

### For Learning New Concepts

| Bad Prompt | Good Prompt |
|-----------|-------------|
| "Write a loop" | "Explain how for loops work with a simple example" |
| "Do functions" | "What's the point of using functions? When should I use them?" |

### When Stuck on Code

| Bad Prompt | Good Prompt |
|-----------|-------------|
| "Fix this" | "Here's my code. It should X but it does Y. What am I missing?" |
| "Make it work" | "I think the problem is in my if statement. Can you check if my logic is right?" |

### For Projects

| Bad Prompt | Good Prompt |
|-----------|-------------|
| "Build me a game" | "I want to build a quiz game. What pieces do I need to think about?" |
| "Write all the code" | "I'm stuck on how to track the score. Can you give me a hint?" |

## AI is a Tutor, Not a Shortcut

Think of AI like a really patient teacher:
- Teachers help you understand things
- Teachers don't take your tests for you
- Teachers are most helpful when you come with specific questions
- You still have to do the learning

The kids who use AI to do their work will be terrible programmers.
The kids who use AI to learn will be amazing programmers.

Which one do you want to be?

## A Learning Journal

Consider keeping a simple journal or notes file:

```markdown
## Things I Learned Today

### 2024-01-15
- `%` gives you the remainder of division (useful for checking even/odd)
- Error: forgot the colon after `if`
- Loops need something that changes or they run forever!

### 2024-01-16
- Functions are like custom blocks in Scratch
- `return` sends a value back out of the function
- Question to explore: What are "methods"?
```

This helps you:
- Remember what you learned
- See your progress over time
- Have notes to look back on instead of asking AI the same thing twice

## The Honest Test

Ask yourself: "If I didn't have AI, could I explain what this code does and write something similar?"

- **If YES:** Great! You learned it. Move on.
- **If NO:** You're not done learning. Study the code more, then try the Explain It Back technique.

## Summary

| Do This | Don't Do This |
|---------|---------------|
| Try first for 10+ minutes | Ask immediately when stuck |
| Ask for explanations and hints | Ask for complete solutions |
| Explain code back to yourself | Copy-paste without understanding |
| Use AI to understand errors | Use AI to write everything |
| Take notes on what you learn | Ask the same questions repeatedly |

**Remember:** The goal isn't to get code written. The goal is to become a coder.

---

*When you're stuck even after trying, check out `when-stuck.md` for debugging strategies!*
