from queue import Queue
import random
import time

q = Queue(maxsize = 3)
request_id = 0

def generate_request():
    global request_id
    request_id += 1
    request = f"Заявка #{request_id}"
    q.put(request)
    print(f" Створено: {request}")


def process_request():
    if not q.empty():
        request = q.get() 
        print(f" Обробляється заявка: {request}")
       
    else:
        print("Черга порожня, немає заявок для обробки.")

def main():
    print("Система обробки заявок запущена (Ctrl+C для виходу).")
    try:
        while True:
            if random.random() < 0.7:  
                generate_request()

            if random.random() < 0.9: 
                process_request()

            time.sleep(1)     
    except KeyboardInterrupt: 
        print("\nПрограма завершена.")

if __name__ == "__main__":
    main()