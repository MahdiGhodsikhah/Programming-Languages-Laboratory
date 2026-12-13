all_votes = [
    ("Ali", "A"),
    ("Sara", "B"),
    ("Reza", "A"),
    ("Ali", "B")
]

voters = set()

for vote in all_votes:
    voters.add(vote[0])

print("Voters:", voters)

print("Number of voters:", len(voters))
