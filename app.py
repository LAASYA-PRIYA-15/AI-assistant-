# AI Assistant Project
# Command Line Version

def answer_questions():
    print("\n--- Answer Questions ---")
    question = input("Ask me a factual question: ")

    # Sample responses (You can expand this)
    if "capital of france" in question.lower():
        print("The capital of France is Paris.")
    elif "eiffel tower" in question.lower():
        print("The Eiffel Tower is a famous landmark in Paris, built in 1889.")
    else:
        print("I'm not sure about that. Try asking about France, Paris, or the Eiffel Tower.")

def summarize_text():
    print("\n--- Summarize Text ---")
    text = input("Enter a paragraph to summarize: ")

    # Simple summarization (just shows first sentence as sample)
    sentences = text.split(".")
    if len(sentences) > 1:
        print("Summary:", sentences[0] + ".")
    else:
        print("Summary:", text)

def generate_creative():
    print("\n--- Generate Creative Content ---")
    choice = input("Do you want a story, poem, or idea? ")

    if "story" in choice.lower():
        print("Once upon a time, a brave dragon protected a tiny village from danger.")
    elif "poem" in choice.lower():
        print("Golden leaves fall down,\nWhispers of autumn surround,\nPeace in every sound.")
    elif "idea" in choice.lower():
        print("How about a science fiction novel where AI controls time travel?")
    else:
        print("I can only create a story, poem, or idea for now.")

def main():
    feedback_log = []

    while True:
        print("\n====== AI Assistant ======")
        print("1. Answer Questions")
        print("2. Summarize Text")
        print("3. Generate Creative Content")
        print("4. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            answer_questions()
        elif choice == "2":
            summarize_text()
        elif choice == "3":
            generate_creative()
        elif choice == "4":
            print("Exiting AI Assistant. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

        # Feedback mechanism
        fb = input("Was this response helpful? (yes/no): ")
        feedback_log.append(fb)

    print("\nUser Feedback Collected:", feedback_log)

if _name_ == "_main_":
    main()