#!/usr/bin/env python3
#!/usr/bin/env python3

#!/usr/bin/env python3

table = 0
while table <= 10:
    mult = 0
    line = ""
    while mult <= 10:
        line += f" {table * mult}"
        mult += 1
    print(f"Table of {table}:")
    print(line)
    table += 1