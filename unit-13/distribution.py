shares = 5120
group_a = 500
complete_share = shares//group_a
reminant = shares%group_a
my_age = 16

print(f"""The available shares are {shares},  The students are: {group_a} The complete shares
are: {complete_share} per person""")
print(f"The reminants of the shares are: {reminant}")


if my_age % 2 == 0:
  print(f"The age is {my_age} and is even")
else:
  print(f"The age {my_age} is odd")

