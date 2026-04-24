from agent import Agent

def main():
    agent = Agent()
    print("ModClaude - Local Coding Assistant")
    print("Type 'exit' to quit, 'reset' to clear memory\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue
            if user_input.lower() == "exit":
                print("Goodbye!")
                break
            if user_input.lower() == "reset":
                agent.reset()
                print("Memory cleared.\n")
                continue

            response = agent.chat(user_input)
            print(f"\nModClaude: {response}\n")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()
