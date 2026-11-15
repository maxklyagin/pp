seconds = int(input("Введите колчество секунд: "))

#a
hours = seconds // 3600
print(hours)

#b
minutes = seconds % 3600
full_minutes = minutes // 60
print(full_minutes)

#B
full_seconds = seconds % 60
print(full_seconds)