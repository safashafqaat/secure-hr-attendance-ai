from fetch_data import agent

print(" HR Attendance Bot Ready (type exit to quit)")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye")
        break

    try:
        response = agent.invoke({"input": user_input})
        print("Bot:", response["output"])
    except Exception as e:
        print("Error:", e)
