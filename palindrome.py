import sys


def is_palindrome(text: str) -> bool:
  # Clean the string: remove spaces/non-alphanumeric chars and convert to lowercase
  cleaned_text = ''.join(char.lower() for char in text if char.isalnum())
  return cleaned_text == cleaned_text[::-1]


if __name__ == '__main__':
  # Use command-line argument if provided, otherwise default to "madam"
  input_string = sys.argv[1] if len(sys.argv) > 1 else 'madam'

  print(f"Checking string: '{input_string}'")
  if is_palindrome(input_string):
    print(f"Result: '{input_string}' IS a palindrome.")
  else:
    print(f"Result: '{input_string}' is NOT a palindrome.")
