# Generative AI Study Notes Assistant - Initial Version


def summarize_notes(text):
  lines = [line.strip() for line in text.split(".") if line.strip()]
  print("\n--- Key Points ---")
  for i, point in enumerate(lines, 1):
    print(f"{i}. {point}")


if __name__ == "__main__":
  sample = input("Paste your study notes here: ")
  summarize_notes(sample)
