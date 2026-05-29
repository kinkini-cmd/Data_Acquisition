# Simple NLP Text Classifier

This is a beginner-friendly Python project that classifies user messages into categories such as:

* Sales
* Support
* General Inquiry

The program uses simple keyword matching to identify the category of a message.

---

## Features

* Detects sales-related messages
* Detects support-related messages
* Handles general inquiries
* Easy to understand for beginners

---

## Technologies Used

* Python

---

## Code

```python
text = input("Enter message: ").lower()

if "price" in text or "buy" in text:
    print("Category: Sales")

elif "failed" in text or "error" in text:
    print("Category: Support")

else:
    print("Category: General Inquiry")
```

---

## How It Works

The program:

1. Takes user input
2. Converts the text to lowercase
3. Checks for keywords
4. Prints the category

---

## Example Outputs

### Example 1

Input:

```text
What is the price of this product?
```

Output:

```text
Category: Sales
```

### Example 2

Input:

```text
Payment failed during checkout
```

Output:

```text
Category: Support
```

### Example 3

Input:

```text
Hello
```

Output:

```text
Category: General Inquiry
```

---

## Future Improvements

* Add Machine Learning classification
* Use NLP libraries like NLTK or spaCy
* Create a web interface
* Add more categories

---

## Author

Dimalsha Kinkini
