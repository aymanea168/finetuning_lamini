import os
from lamini import Lamini
# from llama import BasicModelRunner


non_finetuned = Lamini("meta-llama/Llama-2-7b-hf")

non_finetuned_output = non_finetuned("Tell me how to train my dog to sit")
print(non_finetuned_output)

print(non_finetuned("""Agent: I'm here to help you with your Amazon deliver order.
                    Customer: I didn't get my item
                    Agent: I'm sorry to hear that. Which item was it?
                    Customer: the blanket
                    Agent:"""
                    )
                    )

finetuned_model = Lamini("meta-llama/Llama-2-7b-chat-hf")
finetuned_output = finetuned_model("Tell me how to train my dog to sit")
print(finetuned_output)
print(finetuned_model("""Agent: I'm here to help you with your Amazon deliver order.
                    Customer: I didn't get my item
                    Agent: I'm sorry to hear that. Which item was it?
                    Customer: the blanket
                    Agent:"""
                    )
                    )

chatgpt = Lamini("chat-gpt")
chatgpt_output = chatgpt("Tell me how to train my dog to sit")
print(chatgpt_output)