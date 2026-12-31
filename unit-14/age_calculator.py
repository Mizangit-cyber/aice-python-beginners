year = 2026
print("What is your name")
name = input("input your name: ").strip().title()
print(f"Wellcome Master {name} How Old Are You")
age = int(input("Input your age "))

birth_year = year - age

print(f"You were born in {birth_year}")

if birth_year <= 2008:
  you = "You Are An Adult"
else:
  you = "You Are A Kid"
print(you)
