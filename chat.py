def chatbot():
    print("Welcome to ShopSmart Customer Service!")
    print("Type 'bye' anytime to end the chat.\n")

    while True:
        user_input = input("You: ").lower() 

        if "hello" in user_input or "hi" in user_input:
            print("Bot: Hello! How can I assist you today?")
        
        elif "order" in user_input:
            print("Bot: Please provide your order ID so I can check the status.")
        
        elif "return" in user_input:
            print("Bot: Sure, to return a product, please visit 'My Orders' and click on 'Return Item'.")
        
        elif "refund" in user_input:
            print("Bot: Refunds are processed within 5-7 business days after we receive your return.")
        
        elif "payment" in user_input:
            print("Bot: We accept Credit/Debit Cards, UPI, and Net Banking.")
        
        elif "offers" in user_input or "discount" in user_input:
            print("Bot: You can view current offers on our homepage under the 'Deals' section.")
        
        elif "bye" in user_input or "exit" in user_input:
            print("Bot: Thank you for visiting ShopSmart! Have a great day 😊")
            break
        
        else:
            print("Bot: I'm sorry, I didn't understand that. Can you please rephrase?")

chatbot()
