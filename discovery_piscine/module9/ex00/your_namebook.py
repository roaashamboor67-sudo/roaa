#!/usr/bin/env python3
def array_of_names(persons):
    result = []
    for key in persons:
        first = key.capitalize()
        last = persons[key].capitalize()
        full_name = first + " " + last
        result.append(full_name)
    return result

persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
}

print(array_of_names(persons))
