#!/usr/bin/env python3
def find_the_redheads(family):
    def check(name):
        return family[name] == "red"

    return list(filter(check, family.keys()))

dupont_family = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}
print(find_the_redheads(dupont_family))