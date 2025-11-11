# Expert System for Information Management

def expert_system():
    print("Welcome to SmartInfo Expert System!")
    print("Ask about: course, admission, fees, contact, or timing.")
    print("Type 'exit' to end the session.\n")

    while True:
        user_input = input("You: ").lower()

        if "course" in user_input:
            print("Expert: We offer B.Tech, M.Tech, and MBA programs in various specializations.")

        elif "admission" in user_input:
            print("Expert: Admissions open in June every year. Visit our official website for details.")

        elif "fees" in user_input or "fee" in user_input:
            print("Expert: The average annual fees are ₹80,000 for engineering and ₹1,00,000 for MBA.")

        elif "contact" in user_input:
            print("Expert: You can contact us at +91-9876543210 or email info@smartcollege.edu.")

        elif "timing" in user_input or "office" in user_input:
            print("Expert: Office hours are from 9 AM to 5 PM, Monday to Friday.")

        elif "location" in user_input or "address" in user_input:
            print("Expert: We are located at Smart College Campus, Pune, Maharashtra.")

        elif "library" in user_input:
            print("Expert: The library is open from 8 AM to 8 PM and has over 10,000 books.")

        elif "exit" in user_input or "bye" in user_input:
            print("Expert: Thank you for using SmartInfo Expert System. Goodbye!")
            break

        else:
            print("Expert: Sorry, I don’t have information on that topic. Please try another query.")

expert_system()
