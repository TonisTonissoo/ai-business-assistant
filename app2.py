import requests
URL = "http://localhost:11434/api/chat"
MODEL = "gemma3:1b"
AGENT = "assistant"


def send_and_receive(current_model = MODEL, messages = None, is_exit=False):
    if is_exit:
        payload = {"model": current_model, "keep_alive": 0}
        requests.post(URL, json=payload)
        return -1
    else:
        payload = {"model": current_model, "messages": messages, "keep_alive": -1}
        payload["stream"] = False
        resp = requests.post(URL, json=payload)
        answer = resp.json()["message"]["content"]
        return answer

def update_messages(prompt, chat, who = "user"):
    dictionary = dict(role = who, content = prompt)
    chat.append(dictionary)

def main():
    mem = []
    
    while True:
        prompt = input("Enter your input: ")
        if prompt.lower() == "exit":
            send_and_receive(is_exit=True)
            break
        else:
            update_messages(prompt, mem)
            answer = send_and_receive(messages=mem)
            print(answer)
            update_messages(answer, mem, who=AGENT)

if __name__ == "__main__":
    main()
