def process_payment(wallet_balance, item_price):
    if wallet_balance >= item_price:
        wallet_balance -= item_price
        print("Payment Successful")
        print("Remaining Balance:", wallet_balance)
        return wallet_balance
    else:
        print("Error: Insufficient Balance")
        return wallet_balance


def display_active_queues(queue_list):
    print("Pending Queues")

    for queue in queue_list:
        if queue["status"] == "Pending":
            print(
                f"Queue {queue['queue_id']} | "
                f"{queue['menu']} | "
                f"{queue['status']}"
            )


wallet = 250
wallet = process_payment(wallet, 50)

queues = [
    {
        "queue_id": 1,
        "menu": "Pad Krapow",
        "status": "Pending"
    },
    {
        "queue_id": 2,
        "menu": "Noodle",
        "status": "Ready"
    },
    {
        "queue_id": 3,
        "menu": "Fried Rice",
        "status": "Pending"
    }
]

display_active_queues(queues)