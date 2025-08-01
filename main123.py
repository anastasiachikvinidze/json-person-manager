import json

def add_persons_to_json(filename, count):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            persons = json.load(f)
    except FileNotFoundError:
        persons = []

    if persons:
        last_id = max(person['id'] for person in persons)
    else:
        last_id = 0

    for i in range(count):
        name = input("Enter your name: ")
        age = int(input("Enter your age: "))
        new_person = {
            "id": last_id + 1,
            "name": name,
            "age": age
        }
        persons.append(new_person)
        last_id += 1

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(persons, f, indent=4)

    print(f"{count} new person(s) successfully added to {filename}")



add_persons_to_json("persons.json", 2)
