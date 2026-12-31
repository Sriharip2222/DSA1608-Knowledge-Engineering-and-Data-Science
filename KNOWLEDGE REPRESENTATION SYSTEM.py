print("KNOWLEDGE REPRESENTATION SYSTEM")
print("--------------------------------")

knowledge = {
    "Student": "Srihari",
    "Department": "Computer Science",
    "Subject": "Artificial Intelligence",
    "Language": "Python",
    "College": "Saveetha School of Engineering"
}

print("\nKnowledge Base:")

for key, value in knowledge.items():
    print(key, ":", value)

print("\nKnowledge Query")

query = input("Enter the key to search: ")

if query in knowledge:
    print(query, ":", knowledge[query])
else:
    print("Knowledge not found")
