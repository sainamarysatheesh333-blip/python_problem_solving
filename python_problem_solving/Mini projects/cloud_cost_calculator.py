SMALL_RATE = 3.50
MEDIUM_RATE = 7.00
LARGE_RATE = 14.00
STORAGE_RATE = 2.00
RANSFER_RATE = 7.50
FREE_TRANSFER_GB = 100
GST_RATE = 0.18
MAX_SERVERS = 10
MAX_HOURS = 744

print("=" * 44)
print(" CLOUD COST CALCULATOR (v1.0)")
print("=" * 44)

while True:
    text = input("Number of servers (1-10): ").strip()
    if text.isdigit() and 1 <= int(text) <= MAX_SERVERS:
        servers = int(text)
        break
    print(" Invalid: enter a whole number from 1 to 10.")

compute_cost = 0.0
for n in range(1, servers + 1):
    print(f"\n-- Server {n} of {servers} --")

    while True:
        size = input("Size (small/medium/large) or q to stop: ").strip().lower()
        if size == "small" or size == "medium" or size == "large" or size == "q":
            break
        print(" Invalid: type small, medium, large or q.")

    if size == "q":
        print(" Stopping. Remaining servers are not added.")
    break

    while True:
        text = input("Hours used this month (0-744): ").strip()
        if text.replace(".", "", 1).isdigit() and float(text) <= MAX_HOURS:
            hours = float(text)
            break
        print(" Invalid: enter a number from 0 to 744.")

    if hours == 0:
        print(" Server was off all month: no compute charge.")
        continue

    if size == "small":
        rate = SMALL_RATE
    elif size == "medium":
        rate = MEDIUM_RATE
    else:
        rate = LARGE_RATE

    cost = hours * rate
    compute_cost += cost
    print(f" {size} x {hours:g} h x Rs. {rate:.2f} = Rs. {cost:,.2f}")

print()
while True:
    text = input("Storage in GB: ").strip()
    if text.replace(".", "", 1).isdigit():
        storage_gb = float(text)
        break
    print(" Invalid: enter 0 or a positive number.")

while True:
    text = input("Data transfer out in GB: ").strip()
    if text.replace(".", "", 1).isdigit():
        transfer_gb = float(text)
        break
    print(" Invalid: enter 0 or a positive number.")

while True:
    text = input("Monthly budget in Rs.: ").strip()
    if text.replace(".", "", 1).isdigit() and float(text) > 0:
        budget = float(text)
        break
    print(" Invalid: budget must be a number greater than 0.")

storage_cost = storage_gb * STORAGE_RATE

if transfer_gb > FREE_TRANSFER_GB:
    transfer_cost = (transfer_gb - FREE_TRANSFER_GB) * TRANSFER_RATE
else:
    transfer_cost = 0.0

subtotal = compute_cost + storage_cost + transfer_cost
gst = subtotal * GST_RATE
total = subtotal + gst
used = total / budget

print("\n" + "=" * 44)
print(f"{'Item':<24}{'Amount (Rs.)':>20}")
print("-" * 44)
print(f"{'Compute':<24}{compute_cost:>20,.2f}")
print(f"{'Storage':<24}{storage_cost:>20,.2f}")
print(f"{'Data transfer':<24}{transfer_cost:>20,.2f}")
print(f"{'Subtotal':<24}{subtotal:>20,.2f}")
print(f"{'GST (18%)':<24}{gst:>20,.2f}")
print("-" * 44)
print(f"{'TOTAL':<24}{total:>20,.2f}")
print("=" * 44)

print(f"Budget used: {used:.1%}")
if used <= 0.80:
    print("Status: Within budget")
elif used <= 1.00:
    print("Status: Warning - close to budget")
else:
    print(f"Status: Over budget by Rs. {total - budget:,.2f}")