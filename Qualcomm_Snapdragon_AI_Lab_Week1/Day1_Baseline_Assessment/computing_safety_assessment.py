"""Day 1: self-assessment of computing fundamentals and digital safety."""

print("=" * 58)
print("QUALCOMM SNAPDRAGON AI LAB - WEEK 1 BASELINE")
print("=" * 58)

name = input("Student name: ").strip()
register_no = input("Register number: ").strip()

topics = [
    "Basic computer hardware (CPU, RAM, storage)",
    "Operating-system and file/folder basics",
    "Using a command-line terminal",
    "Creating strong passwords and enabling MFA",
    "Recognising suspicious links and protecting personal data",
    "Following lab and device safety instructions",
]

print("\nRate your current understanding:")
print("1 - Need to learn | 2 - Know a little | 3 - Comfortable")
results = {}

for topic in topics:
    while True:
        choice = input(f"\n{topic} (1/2/3): ").strip()
        if choice in {"1", "2", "3"}:
            results[topic] = {"1": "Need to learn", "2": "Know a little", "3": "Comfortable"}[choice]
            break
        print("Enter 1, 2 or 3.")

print("\nBASELINE SUMMARY")
print("Student:", name)
print("Register number:", register_no)
for topic, level in results.items():
    print(f"- {topic}: {level}")

print("\nUse these actual responses to complete baseline_results.md.")
